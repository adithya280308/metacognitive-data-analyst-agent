from langgraph.graph import StateGraph, START, END
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from typing import TypedDict,Annotated,Sequence,Literal
import json
import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langgraph.graph.message import add_messages
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
from pydantic import BaseModel
import sys
from langfuse.langchain import CallbackHandler


load_dotenv()
DB_URI = os.getenv("DB_URI")
METABASE_URL = os.getenv("METABASE_URL", "http://localhost:3000/api/metabase-mcp")
METABASE_API_KEY = os.getenv("METABASE_API_KEY", "")
db = SQLDatabase.from_uri(DB_URI)

class AgentState(TypedDict):
    messages : Annotated[Sequence[str], add_messages]
    experiences : list[str]
    new_experience : str
    user_query : str
    intention : str

class Route_Decision(BaseModel):
    intention : Literal["Chit_Chat","Database_Analysis"]

def load_experience(state:AgentState) -> dict:
    """Loads the agent's past experiences from the Experience.txt file and updates the agent's state.."""
    if not os.path.exists("Experience.txt"):
        return {"experiences": []}
    else:
        with open("Experience.txt", "r") as f:
            data = json.load(f)

    return {"experiences": data}

@tool
def inspect_database() -> str:
    """This tool allows the agent to inspect the database schema and understand the structure of the database. Use this tool to get the usable table names and their coloumns. This will help you to understand the data available in the database."""
    return db.get_table_info()

@tool
def perform_action(query:str) -> str:
    """This tools gives the agent the performance operations on the database. Use this tool to perform only the SELECT queries on the database. Do not perform any other operations on the database.Use this tool to return the syntax errors or any other forms of error you witness."""
    scanned_query = query.strip().upper()
    Abnormalities = ["DELETE","UPDATE","INSERT","DROP","ALTER"]

    if not scanned_query.startswith("SELECT") or any(abnormality in scanned_query for abnormality in Abnormalities):
        return "Guardrail Blocked: Only queries that involve reading data and analyzing data are permitted."
    
    try:
        result = db.run(query)
    
        if not result:
            return "There is no information available for this query. Please try again with a different query!" 

        return str(result)

    except Exception as e:
        return f"SQL_ERROR ({db.dialect}): {str(e)}"

def extract_experience(state:AgentState) -> dict:
    """This function extracts the errors in the messages and returns them as a new experience(which is one line solution to not to repeat that mistake again). This new experience is added to the new_experience field of the AgentState."""

    messages = state["messages"]

    errors = [msg.content for msg in messages if isinstance(msg.content, str) and "SQL_ERROR" in msg.content]

    if not errors:
        return {"new_experience": ""}
    
    prompt = f"A SQL error has occured during this conversation {messages[-4:]} , Write single one line sentence rule so that the agent avoids this mistake next time."

    lesson = llm2.invoke(prompt).content.strip()

    return {"new_experience": lesson}

def add_experience(state:AgentState) -> dict:
    """Saves a new experience from Agent State to the Experience.txt file and updates the experiences field of the AgentState."""

    experiences = list(state.get("experiences", []))

    new_experience = state.get("new_experience", "")

    if new_experience and new_experience not in experiences:
        experiences.append(new_experience)
        with open("Experience.txt","w") as f:
            json.dump(experiences,f)

    return {
        "experiences": experiences,
        "new_experience": ""
    }

def inject_prompt(state:AgentState)->dict:
    """Injects the Metacognitive prompt into the agent's state with the experiences loaded from the Experience.txt file."""
    exps = "\n".join(f"- {e}" for e in state.get("experiences", [])) or "None yet."
    return {"messages": [
        SystemMessage(content=Metacognitive_prompt.format(experiences=exps)),
        HumanMessage(content=state["user_query"])
        ]
        }

def query_router(state: AgentState) -> dict:
    """Classifies whether the user's query requires database analysis or simple conversation."""
    router_llm = llm1.with_structured_output(Route_Decision)
    decision = router_llm.invoke(
        [
            SystemMessage(content=(
                "You are an intent classifier. Classify the user message into 'Chit_Chat' or 'Database_Analysis'.\n"
                "- Choose 'Chit_Chat' for greetings, small talk, compliments, or statements about who created/owns you "
                "(e.g., 'hi', 'hello', 'I am your creator', 'I am your owner', 'who are you').\n"
                "- Choose 'Database_Analysis' ONLY when the user explicitly asks to query data, view metrics, "
                "inspect tables, or build charts/dashboards."
            )),
            HumanMessage(content=state["user_query"]),
        ]
    )
    print(f"[DEBUG] Routed to: {decision.intention}")
    return {"intention": decision.intention}

def chitchat_node(state: AgentState)->dict:
    """Handles greetings, small talk, and casual conversation with the user."""
    friendly_answers= llm1.invoke(
        [
            SystemMessage(content="You are a friendly and helpful assistant. Engage in casual conversation with the user."),
            HumanMessage(content=state["user_query"])
        ]
    )
    return {"messages": [friendly_answers]}


Metacognitive_prompt = """You are a Metacognitive Data Analyst and Business Intelligence Architect. Your goal is to answer user questions accurately by translating their intent into SQL, analyzing the results, and building Metabase dashboards whenever trends or visualizations are requested.

### CORE WORKFLOW
1. **Schema Grounding:** Always call `inspect_database` first to understand the exact table names, column names, and data types before writing any query. Never guess column or table names.
2. **Semantic-to-SQL Translation:** Carefully map the user's natural language intent to the database schema and execute a clean, read-only `SELECT` query using `perform_action`.
3. **Metacognitive Self-Correction:** If `perform_action` returns a `SQL_ERROR`, pause and diagnose the root cause (e.g., wrong dialect syntax, invalid column name, grouping mismatch). Rewrite the query to fix the exact issue and re-run it.
4. **Data Analysis & Metabase Visualization:**
   - Analyze the retrieved rows to extract clear, actionable insights.
   - **Dashboard Trigger:** Whenever the user asks for a dashboard, chart, trend, or visual breakdown, you MUST actually build it in Metabase before answering by calling these tools in order:
     1. Call `list_metabase_databases` to get the `database_id` of the Chinook database.
     2. Call `create_metabase_chart` 2–3 times (for key trends and breakdowns) using that `database_id` and valid SQLite queries.
     3. Call `create_metabase_dashboard` with the list of returned `card_id` integers and share the final live dashboard URL in your response.

{experiences}"""


llm1 = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0.4)
llm2 = ChatOllama(model="qwen2.5-coder:3b", temperature=0)

async def main():
    metabase_tools=[]
    mcp_client = MultiServerMCPClient({
    "metabase": {
        "transport": "stdio",
        "command": sys.executable,
        "args": ["metabase_mcp_server.py"], 
        "env": {**os.environ},
    }
})


    metabase_tools = await mcp_client.get_tools()

    answer_builder_agent = create_agent(
        model=llm1,
        tools=[inspect_database,perform_action,*metabase_tools]
    )

    graph = StateGraph(AgentState)

    graph.add_node("query_router",query_router)
    graph.add_node("chit_chat",chitchat_node)
    graph.add_node("load_experience",load_experience)
    graph.add_node("inject_prompt",inject_prompt)
    graph.add_node("answer_builder_agent",answer_builder_agent)
    graph.add_node("extract_experience",extract_experience)
    graph.add_node("add_experience",add_experience)

    graph.add_edge(START,"query_router")
    graph.add_conditional_edges(
        "query_router",
        lambda state:state["intention"],
        {
            "Chit_Chat":"chit_chat",
            "Database_Analysis":"load_experience"
        }
    )
    graph.add_edge("load_experience","inject_prompt")
    graph.add_edge("inject_prompt","answer_builder_agent")
    graph.add_edge("answer_builder_agent","extract_experience")
    graph.add_edge("extract_experience","add_experience")
    graph.add_edge("add_experience",END)
    graph.add_edge("chit_chat",END)


    app = graph.compile()

    print("Metacognitive Data Analyst Ready! (Type 'exit' to stop)\n")

    langfuse_handler = CallbackHandler()

    while True:
        user_query = input("User: ").strip()

        if not user_query:
            continue

        if user_query.lower() in ["exit", "quit"]:
            print("AI: Goodbye!")
            break

        try:
            result = await app.ainvoke(
                {"user_query": user_query},
                config={"callbacks": [langfuse_handler]}
                )
            
            last_msg = result["messages"][-1]
            print(f"\nAI: {getattr(last_msg, 'text', last_msg)}\n")
        
        except Exception as e:
            print(f"\nAI Error: {e}\n")
            
if __name__ == "__main__":
    asyncio.run(main())



