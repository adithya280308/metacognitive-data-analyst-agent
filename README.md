# 🧠 Metacognitive Data Analyst Agent

### An Experience-Augmented Agentic System for Database Analytics and Business Intelligence

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/LangGraph-Graph_Orchestration-7C3AED?style=for-the-badge)
![MCP](https://img.shields.io/badge/MCP-Tool_Integration-black?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge)
![Ollama](https://img.shields.io/badge/Ollama-Local_Inference-black?style=for-the-badge)
![Metabase](https://img.shields.io/badge/Metabase-BI_Platform-509EE3?style=for-the-badge)
![Langfuse](https://img.shields.io/badge/Langfuse-Observability-orange?style=for-the-badge)

---

## ⚡ Overview

The **Metacognitive Data Analyst Agent** is an agentic data analytics application that accepts natural-language questions, inspects a connected relational database, executes SQL queries, interprets query results, and can provision visualizations through Metabase.

The system uses **LangGraph** to orchestrate the application workflow and **LangChain** to construct the tool-using analytical agent. It also implements an experience-management mechanism: SQL execution errors are examined by a local Qwen model, concise corrective lessons are persisted in `Experience.txt`, and previously stored lessons are injected into subsequent analytical prompts.

The experience mechanism is prompt- and context-based. It does not fine-tune or update the underlying language model's weights.

### Core Capabilities

- 🧭 **Intent Routing:** Classifies incoming requests into conversational and database-analysis paths using Gemini and Pydantic structured output.
- 🗃️ **Schema Introspection:** Inspects database tables and schema information to ground SQL generation.
- 🛠️ **Tool-Augmented SQL Analysis:** Uses a LangChain agent to select and invoke database tools.
- 🧠 **Experience Persistence:** Extracts lessons associated with SQL errors and stores them for later analytical sessions.
- 🔄 **Experience Reinjection:** Loads stored lessons and incorporates them into the analytical agent's prompt.
- 📊 **Business Intelligence Integration:** Discovers and invokes Metabase capabilities through an MCP client.
- 🔍 **Execution Tracing:** Integrates Langfuse for application and model observability.

---

## 🏗️ Architecture

The application separates workflow orchestration, agent execution, model inference, and external infrastructure.

### High-Level Architecture

```mermaid
flowchart TB
    USER(["👤 User Query"])

    subgraph ORCHESTRATION["LANGGRAPH · ORCHESTRATION LAYER"]
        direction TB
        ROUTER["Intent Router<br/>Gemini + Pydantic"]
        DECISION{"Intent Classification"}
        CHAT["Chit-Chat Node"]
        LOAD["Experience Loader"]
        INJECT["Metacognitive Prompt Injection"]
        AGENT["LangChain Answer Builder Agent"]
        EXTRACT["Experience Extraction"]
        SAVE["Experience Persistence"]

        ROUTER --> DECISION
        DECISION -->|Chit_Chat| CHAT
        DECISION -->|Database_Analysis| LOAD
        LOAD --> INJECT
        INJECT --> AGENT
        AGENT --> EXTRACT
        EXTRACT --> SAVE
    end

    subgraph EXECUTION["AGENT EXECUTION · TOOL LAYER"]
        direction LR
        SCHEMA["Database Schema Inspection"]
        SQL["SQL Query Execution"]
        MCP["Metabase MCP Tools"]
    end

    subgraph INFERENCE["MODEL INFERENCE"]
        direction LR
        GEMINI["Google Gemini"]
        QWEN["Qwen 2.5 Coder"]
    end

    subgraph INFRASTRUCTURE["DATA & OBSERVABILITY"]
        direction LR
        DATABASE[("Chinook SQL Database")]
        EXPERIENCE[("Experience.txt")]
        METABASE["Metabase"]
        LANGFUSE["Langfuse"]
    end

    USER --> ROUTER

    AGENT -.-> SCHEMA
    AGENT -.-> SQL
    AGENT -.-> MCP

    SCHEMA --> DATABASE
    SQL --> DATABASE
    MCP --> METABASE

    ROUTER -.-> GEMINI
    CHAT -.-> GEMINI
    AGENT -.-> GEMINI
    EXTRACT -.-> QWEN

    LOAD <--> EXPERIENCE
    SAVE --> EXPERIENCE

    AGENT -.-> LANGFUSE
    EXTRACT -.-> LANGFUSE

    CHAT --> RESPONSE(["💬 Conversational Response"])
    SAVE --> RESPONSE

    classDef entry fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E,stroke-width:2px
    classDef orchestration fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95,stroke-width:1.5px
    classDef agent fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A,stroke-width:2px
    classDef execution fill:#D1FAE5,stroke:#059669,color:#064E3B,stroke-width:1.5px
    classDef inference fill:#FEF3C7,stroke:#D97706,color:#78350F,stroke-width:1.5px
    classDef infrastructure fill:#F1F5F9,stroke:#64748B,color:#334155,stroke-width:1.5px
    classDef decision fill:#FCE7F3,stroke:#DB2777,color:#831843,stroke-width:2px

    class USER,RESPONSE entry
    class ROUTER,CHAT,LOAD,INJECT,EXTRACT,SAVE orchestration
    class AGENT agent
    class DECISION decision
    class SCHEMA,SQL,MCP execution
    class GEMINI,QWEN inference
    class DATABASE,EXPERIENCE,METABASE,LANGFUSE infrastructure

    style ORCHESTRATION fill:#F8FAFC,stroke:#64748B,stroke-width:2px
    style EXECUTION fill:#F0FDF4,stroke:#059669,stroke-width:1.5px
    style INFERENCE fill:#FFFBEB,stroke:#D97706,stroke-width:1.5px
    style INFRASTRUCTURE fill:#F8FAFC,stroke:#94A3B8,stroke-width:1.5px
```

### LangGraph Execution Flow

```mermaid
flowchart TD
    START(["START"]) --> ROUTER["query_router"]
    ROUTER --> DECISION{"Intent Classification"}

    DECISION -->|Chit_Chat| CHAT["chit_chat"]
    DECISION -->|Database_Analysis| LOAD["load_experience"]

    LOAD --> INJECT["inject_prompt"]
    INJECT --> AGENT["answer_builder_agent"]
    AGENT --> EXTRACT["extract_experience"]
    EXTRACT --> SAVE["add_experience"]

    CHAT --> END_CHAT(["END"])
    SAVE --> END_ANALYSIS(["END"])

    classDef endpoint fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A,stroke-width:2px
    classDef process fill:#F1F5F9,stroke:#64748B,color:#334155,stroke-width:1.5px
    classDef decision fill:#FCE7F3,stroke:#DB2777,color:#831843,stroke-width:2px
    classDef agent fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95,stroke-width:2px

    class START,END_CHAT,END_ANALYSIS endpoint
    class ROUTER,CHAT,LOAD,INJECT,EXTRACT,SAVE process
    class DECISION decision
    class AGENT agent
```

### Architecture Responsibilities

| Component | Responsibility |
|---|---|
| LangGraph | Conditional routing, state transitions, and workflow orchestration |
| LangChain agent | Analytical reasoning and tool selection |
| Gemini | Intent classification and analytical language-model operations |
| Qwen 2.5 Coder via Ollama | Synthesis of corrective experiences from execution context |
| Database tools | Schema inspection and SQL execution |
| MCP client | Discovery and invocation of Metabase tools |
| Experience store | Persistence and retrieval of corrective lessons |
| Langfuse | Execution tracing and observability |

### State Management

The LangGraph workflow uses a shared state object to carry information between nodes. The implementation includes fields for:

| State Field | Purpose |
|---|---|
| `messages` | Conversation and agent execution messages |
| `experiences` | Previously persisted experiences |
| `new_experience` | Newly extracted experience |
| `user_query` | Original user request |
| `intention` | Classified request category |

The `add_messages` reducer is used to manage message updates in the graph state.

---

## 🧠 Experience Management

The experience-management mechanism is designed to make subsequent analytical interactions benefit from previously encountered SQL failures.

1. **Error Identification:** The experience-extraction node examines the agent's messages for SQL execution errors.
2. **Lesson Synthesis:** A local Qwen 2.5 Coder model analyzes the relevant context and produces a concise corrective lesson.
3. **Persistence:** The lesson is stored in `Experience.txt` in JSON format, with duplicate checking.
4. **Retrieval:** At the beginning of a later database-analysis workflow, stored experiences are loaded.
5. **Prompt Augmentation:** Retrieved experiences are incorporated into the analytical agent's prompt.

This is an experience-augmented prompting mechanism, not model fine-tuning or autonomous weight learning.

---

## 🛠️ Tooling & Integrations

| Tool / Integration | Implementation | Purpose |
|---|---|---|
| `inspect_database` | LangChain tool | Retrieves database schema information |
| `perform_action` | LangChain tool | Executes SQL operations |
| Metabase tools | MCP integration | Supports Metabase operations such as chart and dashboard provisioning |

### Database Analysis Lifecycle

1. Inspect the database schema.
2. Map the user's analytical question to relevant tables and columns.
3. Generate a SQL query grounded in the available schema.
4. Execute the query through the database tool.
5. Interpret the returned data and formulate the response.

### Metabase MCP Integration

The application uses `MultiServerMCPClient` from the LangChain MCP adapters to connect to a Metabase MCP server and discover its available tools.

```mermaid
sequenceDiagram
    autonumber
    participant A as LangChain Agent
    participant C as MCP Client
    participant S as Metabase MCP Server
    participant M as Metabase

    A->>C: Request available tools
    C->>S: Establish MCP connection
    S-->>C: Advertise tool definitions
    C-->>A: Expose discovered tools

    A->>S: Request database metadata
    S->>M: Retrieve database information
    M-->>S: Database metadata
    S-->>A: Database identifier

    A->>S: Request chart creation
    S->>M: Create chart
    M-->>S: Chart identifier
    S-->>A: Chart result

    A->>S: Request dashboard creation
    S->>M: Create dashboard
    M-->>S: Dashboard details
    S-->>A: Dashboard URL
```

The exact operations available depend on the tools exposed by the configured Metabase MCP server.

---

## ⚙️ Technology Stack

| Technology | Role |
|---|---|
| Python | Application runtime |
| LangChain | Agent construction and tool execution |
| LangGraph | Stateful workflow orchestration |
| Google Gemini | Intent classification and analytical reasoning |
| Pydantic | Structured output validation |
| Ollama | Local model inference |
| Qwen 2.5 Coder | Experience synthesis |
| SQLDatabase | Database connectivity and schema inspection |
| Model Context Protocol (MCP) | External tool integration |
| Metabase | Business Intelligence and visualization |
| Langfuse | Observability and tracing |

---

## 📁 Repository Structure

```text
Metacognitive-Data-Analyst/
│
├── agent.py
├── metabase_mcp_server.py
├── Experience.txt
├── chinook.db
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| `agent.py` | Main application, agent construction, state definitions, and LangGraph workflow |
| `metabase_mcp_server.py` | Metabase MCP server integration |
| `Experience.txt` | Persistent experience store |
| `chinook.db` | SQLite Chinook sample database |
| `requirements.txt` | Python dependency definitions |
| `.env.example` | Environment-variable template |
| `.gitignore` | Excluded files and local configuration |

---

## 🚀 Setup & Execution

### Prerequisites

- Python 3.10+
- Ollama installed and running
- Google Gemini API key
- Metabase instance and compatible MCP server
- Langfuse credentials if tracing is enabled

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd Metacognitive-Data-Analyst
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file using `.env.example` as the template. Populate the required credentials and connection settings.

Typical configuration values may include:

```env
GOOGLE_API_KEY=your_google_api_key
DB_URI=your_database_connection_string

LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_HOST=your_langfuse_host
```

Configure the Metabase MCP connection using the variables and transport settings expected by `metabase_mcp_server.py`.

Do not commit `.env` or real credentials to version control.

### 5. Initialize the Local Model

```bash
ollama pull qwen2.5-coder:3b
```

Ensure the Ollama service is running and the model is available locally.

### 6. Run the Application

```bash
python agent.py
```

---

## 🔐 Security & Reliability

The current implementation should be treated as a development-stage application. The following controls are important before deployment in an environment containing sensitive or business-critical data.

| Area | Current Design | Production Hardening |
|---|---|---|
| SQL execution | Application-level query restrictions | Read-only database credentials and SQL AST validation |
| Database access | Configured database connection | Least-privilege roles and network restrictions |
| Experience persistence | JSON file | Transactional storage and concurrent-write handling |
| Error handling | LLM-assisted experience synthesis | Bounded retries, error classification, and recovery policies |
| MCP integration | Dynamically discovered tools | Tool allowlisting, authentication, and authorization |
| Observability | Langfuse integration | Centralized logs, metrics, tracing, and alerting |
| Graph state | In-memory workflow state | Persistent checkpointing and session isolation |

> ⚠️ Application-level SQL keyword checks alone do not provide a reliable security boundary. Enforce read-only permissions at the database level and independently validate generated queries before execution.

---

## 🗺️ Future Engineering Roadmap

- [ ] 🗄️ Migrate file-based experience persistence to a transactional database.
- [ ] 🔎 Implement semantic retrieval over accumulated experiences.
- [ ] 🛡️ Introduce SQL AST validation and database-level authorization.
- [ ] 🔁 Implement bounded retries and structured failure recovery.
- [ ] 📈 Add analytical response evaluation and query-quality metrics.
- [ ] 🧩 Extend the workflow into specialized multi-agent analytical pipelines.
- [ ] 🌐 Expose the application through FastAPI.
- [ ] 🐳 Containerize the application and supporting services with Docker.
- [ ] ☁️ Implement deployment automation and centralized observability.

---

## 👨‍💻 Author

**Adithya**

AI Engineering · Agentic AI · LLM Systems

---

<p align="center">
  <strong>From Tool-Augmented Reasoning to Experience-Augmented Analytics.</strong>
  <br>
  <sub>Building agentic systems that retain corrective experiences across analytical interactions.</sub>
</p>
