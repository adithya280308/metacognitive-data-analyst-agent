# 🧠 MetaCognitive Data Analyst Agent

An AI data analyst that turns natural-language questions into SQL, records lessons from its own SQL errors, and builds Metabase charts and dashboards. Built with **LangGraph**, **Gemini**, **Ollama**, **MCP** and **Langfuse**.

## 📑 Contents

- [Features](#-features)
- [Architecture](#️-architecture)
- [Demo](#-demo)
- [Metabase MCP Server](#-metabase-mcp-server)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
- [Project Structure](#-project-structure)
- [Security](#-security)
- [Roadmap](#️-roadmap)

## ✨ Features

- **Intent routing:** separates small talk from database analysis.
- **Schema grounding:** the agent is instructed to inspect the schema before writing SQL.
- **Self-correction:** SQL errors are returned to the agent so it can rewrite and retry.
- **Experience memory:** a local model turns errors into one-line rules, saved and reused in later queries.
- **Automated visualization:** charts and dashboards are created in Metabase through MCP tools.
- **Read-only query tool:** `perform_action` accepts only `SELECT` statements.
- **Observability:** runs are traced with Langfuse.

## 🏗️ Architecture

<p align="center">
  <img src="assets/architecture.png" alt="LangGraph architecture of the MetaCognitive Data Analyst" width="650">
</p>

| Node | Responsibility |
|---|---|
| `query_router` | Classifies the message as `Chit_Chat` or `Database_Analysis` |
| `chit_chat` | Handles casual conversation |
| `load_experience` | Reads past lessons from `Experience.txt` |
| `inject_prompt` | Adds those lessons to the system prompt |
| `answer_builder_agent` | ReAct agent that queries data and calls Metabase tools |
| `extract_experience` | Distills a SQL error into a rule (Qwen 2.5 Coder) |
| `add_experience` | Saves new, non-duplicate rules |

## 🎬 Demo

### Agent execution

A single request leads the agent to analyze the Chinook database and create three saved charts: monthly sales trend, top genres and top countries.

![Agent running in the terminal](assets/agent-execution.png)

### Monthly sales trend

60 months of revenue, from January 2021 to December 2025.

![Monthly Sales Trend line chart in Metabase](assets/monthly-sales-trend.png)

### Top genres by sales

Rock leads with 826.65 in total sales, followed by Latin and Metal.

![Top Genres by Sales bar chart in Metabase](assets/top-genres-by-sales.png)

## 🔌 Metabase MCP Server

`metabase_mcp_server.py` runs over `stdio` and connects the agent to the Metabase REST API.

![Metabase MCP server implementation](assets/metabase-mcp-implementation.png)

| Tool | Purpose |
|---|---|
| `list_metabase_databases` | Finds the ID of the connected database |
| `create_metabase_chart` | Saves a SQL question with a chosen visualization |
| `create_metabase_dashboard` | Groups saved charts into a dashboard |

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Orchestration | LangGraph, LangChain |
| Reasoning model | Gemini 3.5 Flash Lite |
| Experience model | Qwen 2.5 Coder 3B (Ollama) |
| Tool protocol | Model Context Protocol (MCP) |
| Database | SQLite (Chinook) |
| Visualization | Metabase |
| Tracing | Langfuse |

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com)
- A running [Metabase](https://www.metabase.com) instance and API key
- A Google AI API key
- Langfuse project keys

### 1. Install

```bash
git clone <your-repository-url>
cd <repository-folder>

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

ollama pull qwen2.5-coder:3b
```

### 2. Start Metabase

Skip this if Metabase is already running. With Docker (on Windows, use PowerShell):

```bash
docker run -d -p 3000:3000 --name metabase -v "${PWD}/chinook.db:/data/chinook.db" metabase/metabase
```

Open `http://localhost:3000`, add a SQLite database with the path `/data/chinook.db`, then create an API key in the admin settings.

### 3. Configure

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
DB_URI=sqlite:///chinook.db

METABASE_URL=http://localhost:3000
METABASE_API_KEY=your_metabase_api_key

LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_HOST=https://cloud.langfuse.com
```

### 4. Run

```bash
python agent.py
```

Example prompts:

```text
Which genres generate the most revenue?
Analyze the database and create a dashboard showing the key trends.
```

Type `exit` or `quit` to stop.

## 📁 Project Structure

```text
.
├── agent.py                  # LangGraph workflow and CLI
├── metabase_mcp_server.py    # MCP tools for Metabase
├── config.py                 # Configuration
├── chinook.db                # Sample database
├── Experience.txt            # Learned rules (JSON)
├── requirements.txt
├── .env.example
└── assets/                   # README images
```

## 🔒 Security

- `perform_action` rejects non-`SELECT` queries using a keyword filter. This is a basic guardrail, not a full security boundary.
- SQL sent to `create_metabase_chart` does not pass through that filter.
- For real data, connect with a read-only database user and restrict the Metabase API key's permissions.
- Keep `.env` out of version control.

## 🗺️ Roadmap

- [ ] Parser-based SQL validation, including support for `WITH` queries
- [ ] Conversation memory across turns
- [ ] Guaranteed dashboard creation after charts are saved
- [ ] Automated tests and evaluation set
- [ ] Docker Compose setup
