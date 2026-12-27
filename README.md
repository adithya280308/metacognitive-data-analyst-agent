# Metacognitive Data Analyst Agent

### An experience-augmented agentic system for database analytics and business intelligence

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/LangGraph-7C3AED?style=for-the-badge)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge)
![MCP](https://img.shields.io/badge/Model_Context_Protocol-black?style=for-the-badge)
![Metabase](https://img.shields.io/badge/Metabase-509EE3?style=for-the-badge)

---

## Overview

The **Metacognitive Data Analyst Agent** is a natural-language data analytics application built around a LangGraph-orchestrated workflow. It routes user requests, performs database analysis through tools, and integrates with Metabase to create business intelligence visualizations.

The project also includes an experience-management mechanism intended to retain corrective lessons from SQL execution errors and make those lessons available to later analytical requests.

## Demonstration

### Agent execution

The agent receives a natural-language request to analyse the database and create a dashboard. In the demonstrated run, it reports creating three Metabase visualizations: a monthly sales trend, top genres by sales, and top countries by revenue.

![Agent execution in VS Code](assets/agent-execution.png)

### Generated Metabase visualizations

**Monthly Sales Trend**

A time-series visualization of monthly sales across the available data.

![Monthly Sales Trend](assets/monthly-sales-trend.png)

**Top Genres by Sales**

A bar chart comparing sales across music genres.

![Top Genres by Sales](assets/top-genres-by-sales.png)

### Metabase MCP implementation

The project includes an MCP server implementation that exposes Metabase operations as tools. The visible implementation includes database discovery and chart-creation functionality.

![Metabase MCP implementation](assets/metabase-mcp-implementation.png)

## Core capabilities

- **Intent routing:** Routes incoming requests to conversational or database-analysis handling.
- **Database analysis:** Uses database schema information to ground analytical SQL generation.
- **Tool-based execution:** Exposes database operations to the agent through tools.
- **Experience management:** Extracts and persists corrective lessons associated with SQL execution errors for later prompt use.
- **Metabase integration:** Connects to Metabase through MCP to discover databases and create visualizations.
- **Business intelligence output:** Produces charts that make analytical results easier to inspect.

## Architecture

The application is organized around these logical components:

| Component | Responsibility |
|---|---|
| LangGraph workflow | Routes requests and coordinates application steps |
| Intent router | Classifies the incoming request |
| LangChain analytical agent | Reasons over the request and selects available tools |
| Database tools | Inspect schema and execute analytical queries |
| Experience management | Loads and persists corrective lessons |
| Metabase MCP server | Exposes Metabase operations to the agent |
| Metabase | Stores and renders analytical visualizations |

## Experience management

The experience-management mechanism is designed to make subsequent analytical requests benefit from previously encountered SQL errors.

1. The analytical workflow examines execution context for SQL errors.
2. A local language model is used to synthesize a concise corrective lesson.
3. The lesson is persisted in `Experience.txt`.
4. Later analytical requests load the stored experiences.
5. Retrieved experiences are incorporated into the analytical prompt.

This is experience-augmented prompting and persistence. It does not imply model fine-tuning or modification of model weights.

## Technology stack

| Technology | Role |
|---|---|
| Python | Application runtime |
| LangGraph | Stateful workflow orchestration |
| LangChain | Agent construction and tool integration |
| Google Gemini | Language-model operations and request routing |
| Pydantic | Structured data validation |
| Ollama | Local model inference |
| Qwen 2.5 Coder | Local experience synthesis |
| SQLDatabase | Database connectivity and schema inspection |
| Model Context Protocol (MCP) | Metabase tool integration |
| Metabase | Business intelligence and visualization |

## Repository structure

```text
Metacognitive-Data-Analyst/
├── agent.py
├── config.py
├── metabase_mcp_server.py
├── Experience.txt
├── chinook.db
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup and execution

### Prerequisites

- Python 3.10+
- Ollama installed and running
- Google Gemini API key
- Metabase instance and configured MCP connection

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_PROJECT_DIRECTORY>
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\\Scripts\\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as the template. Add the credentials and connection settings required by the application and Metabase MCP server.

Do not commit `.env` or credentials to version control.

### 5. Start the local model

```bash
ollama pull qwen2.5-coder:3b
```

Ensure Ollama is running and the configured model is available.

### 6. Run the agent

```bash
python agent.py
```

## Security considerations

Treat the current application as a development-stage system unless its security controls have been independently validated.

- Use read-only database credentials for analytical queries.
- Validate generated SQL independently of prompt instructions.
- Restrict database and Metabase credentials to the minimum required permissions.
- Keep API keys and connection strings outside source control.
- Apply authentication and authorization to exposed tools.
- Add bounded retries, timeouts, and structured error handling before deployment.

Application-level SQL keyword checks alone are not a sufficient SQL security boundary.

## Future improvements

- [ ] Replace file-based experience storage with a transactional persistence layer.
- [ ] Add semantic retrieval for relevant historical experiences.
- [ ] Strengthen SQL validation and database authorization.
- [ ] Add automated evaluation for SQL correctness and analytical response quality.
- [ ] Add persistent graph checkpointing and session isolation.
- [ ] Containerize the application and supporting services.
- [ ] Expand observability with structured traces, metrics, and error monitoring.

---

**Author:** Adithya

*From tool-augmented reasoning to experience-augmented analytics.*
