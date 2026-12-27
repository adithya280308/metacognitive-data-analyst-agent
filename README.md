<div align="center">

# 🧠 Metacognitive Data Analyst Agent

**An autonomous, self-improving Business Intelligence & Text-to-SQL agent powered by LangGraph, Model Context Protocol (MCP), and Metabase.**

![Python](https://shields.io)
![LangGraph](https://shields.io)
![Gemini](https://shields.io)
![Ollama](https://shields.io)
![Metabase](https://shields.io)
![Langfuse](https://shields.io)

</div>

---

## 📖 Overview

Traditional Text-to-SQL bots suffer from **stateless amnesia**—when they hallucinate a column name, misuse a SQL dialect function, or fail a `GROUP BY` constraint, they repeat the exact same mistake in future sessions.

The **Metacognitive Data Analyst Agent** solves this with a **closed-loop reflection and memory system**:
1. **Schema-First Grounding:** Always inspects the database schema before writing queries to avoid hallucinated tables or columns.
2. **In-Turn Self-Correction:** Catches SQL execution errors, diagnoses the root cause, and rewrites the query immediately.
3. **Cross-Session Learning (`Experience.txt`):** Uses a local LLM (`qwen2.5-coder:3b` via Ollama) to extract one-line preventative rules from any `SQL_ERROR` and injects them into future runs.
4. **Automated Metabase Dashboards (MCP):** Connects to a custom **Metabase MCP server** over `stdio` to generate live SQL charts and assemble interactive dashboards automatically.

---

## ✨ Key Features

* **🔀 Intent-Based Routing:** Classifies queries into `Chit_Chat` or `Database_Analysis` using structured outputs so casual messages don't trigger unnecessary tool overhead.
* **🧠 Dual-LLM Architecture:**
  * **Cloud Reasoning (`ChatGoogleGenerativeAI`):** Handles intent classification, SQL generation, data analysis, and MCP tool calls.
  * **Local Reflection (`ChatOllama` / `qwen2.5-coder:3b`):** Runs locally at zero API cost to convert errors into reusable rules.
* **🛡️ Read-Only SQL Guardrails:** Blocks any query that does not start with `SELECT` or contains mutating keywords (`INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`).
* **📊 Live Metabase Chart & Dashboard Creation:** Automatically discovers the Metabase database ID, creates multiple charts, and returns a shareable dashboard URL.
* **🔭 End-to-End Observability:** Integrated with **Langfuse** to trace every node, tool call, latency metric, and error.

---

## 🏗️ LangGraph Architecture

```mermaid
flowchart TD
    START([🚀 START]) --> router{query_router<br/>Intent Classification}

    router -->|Chit_Chat| chat[💬 chit_chat<br/>Conversational Response]
    router -->|Database_Analysis| load[📂 load_experience<br/>Read Experience.txt]

    load --> inject[💉 inject_prompt<br/>Format Metacognitive Prompt + Rules]
    inject --> agent[🤖 answer_builder_agent<br/>ReAct Tool-Calling Loop]

    subgraph Tools & External Integrations
        direction LR
        schema[🔍 inspect_database<br/>SQLAlchemy Schema]
        query[⚡ perform_action<br/>Read-Only SELECT Guardrail]
        mcp[📊 Metabase MCP Server<br/>stdio Transport]
    end

    agent <--> schema
    agent <--> query
    agent <--> mcp

    mcp <--> mb[(Metabase Instance<br/>Charts & Dashboards)]
    schema <--> db[(chinook.db<br/>SQLite Database)]
    query <--> db

    agent --> extract[🧪 extract_experience<br/>Ollama qwen2.5-coder:3b]
    extract --> add[💾 add_experience<br/>Deduplicate & Persist JSON]

    chat --> END([🏁 END])
    add --> END

    style START fill:#10b981,stroke:#059669,color:#fff
    style END fill:#ef4444,stroke:#dc2626,color:#fff
    style router fill:#f59e0b,stroke:#d97706,color:#fff
    style agent fill:#3b82f6,stroke:#2563eb,color:#fff
    style extract fill:#8b5cf6,stroke:#7c3aed,color:#fff
    style add fill:#8b5cf6,stroke:#7c3aed,color:#fff
```

---

## 📁 Project Structure

```text
metacognitive-data-analyst-agent/
├── agent.py                  # Main LangGraph workflow, tools, and CLI loop
├── metabase_mcp_server.py    # Custom MCP server exposing Metabase API tools
├── chinook.db                # Sample SQLite database
├── Experience.txt            # Auto-updated JSON memory of learned SQL rules
├── .env.example              # Template for required environment variables
├── .gitignore                # Git ignore rules
└── README.md                 # Project documentation
```

---

## 📋 Prerequisites

Before running the project, make sure you have:

1. **Python 3.10 or higher**
2. **Ollama** installed and running locally with the reflection model pulled:
   ```bash
   ollama pull qwen2.5-coder:3b
   ```
3. **Metabase** running locally (default: `http://localhost:3000`) with `chinook.db` connected and an active **Metabase API Key**.
4. **Google Gemini API Key** and **Langfuse API Keys**.

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com
cd metacognitive-data-analyst-agent
```

### 2. Create & Activate a Virtual Environment
```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```bash
pip install langgraph langchain langchain-google-genai langchain-ollama \
            langchain-community langchain-mcp-adapters sqlalchemy \
            python-dotenv pydantic langfuse
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and fill in your credentials:
```bash
cp .env.example .env
```

```env
# Google Gemini
GOOGLE_API_KEY=your_google_gemini_api_key

# SQLite / SQLAlchemy Database URI
DB_URI=sqlite:///chinook.db

# Metabase Configuration
METABASE_URL=http://localhost:3000/api/metabase-mcp
METABASE_API_KEY=your_metabase_api_key

# Langfuse Observability
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
LANGFUSE_HOST=https://langfuse.com
```

---

## 💻 Usage

Run the agent from your terminal:
```bash
python agent.py
```

### Example Queries

* **Casual Chat (`Chit_Chat` route):**
  ```text
  User: Hi! Who are you and what can you do?
  ```

* **SQL Data Analysis (`Database_Analysis` route):**
  ```text
  User: Which top 5 countries have spent the most in total, and what is their average order value?
  ```

* **Automated Dashboard Generation (`Database_Analysis` + Metabase MCP):**
  ```text
  User: Build a Metabase dashboard showing monthly revenue trends, top-selling genres, and sales by support rep.
  ```

Type `exit` or `quit` to stop the agent.

---

## 🧠 How the Metacognitive Loop Works

1. **Error Capture:** If `perform_action` catches a database exception, it returns `SQL_ERROR (<dialect>): <message>` back to the agent so it can self-correct mid-turn.
2. **Post-Turn Reflection (`extract_experience`):** After answering, `qwen2.5-coder:3b` scans recent messages for `SQL_ERROR` tags and writes a single preventative rule.
3. **Memory Persistence (`add_experience`):** Deduplicates the new rule and saves it to `Experience.txt`.
4. **Prompt Injection (`load_experience` + `inject_prompt`):** Loads all saved rules at the start of future runs so the agent avoids repeating past mistakes.

---

## 🔧 Troubleshooting

| Issue | Fix |
| :--- | :--- |
| Ollama connection error | Run `ollama serve` in a separate terminal and verify `ollama list` shows `qwen2.5-coder:3b`. |
| Metabase MCP server fails | Confirm Metabase is running at `METABASE_URL` and `METABASE_API_KEY` is valid. |
| `Guardrail Blocked` message | Only read-only `SELECT` queries are permitted by `perform_action`. |
| Langfuse traces missing | Check `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, and `LANGFUSE_HOST` in `.env`. |

---

## 📄 License

Distributed under the **MIT License**.

