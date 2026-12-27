Metacognitive Data Analyst Agent

An autonomous, self-improving Business Intelligence and Data Analyst agent built with LangGraph, Model Context Protocol (MCP), Gemini, Ollama (Qwen 2.5 Coder), Metabase, and Langfuse.
Instead of stopping at text-based SQL answers, this agent routes user intent, inspects database schemas with read-only guardrails, builds live interactive dashboards in Metabase via a custom FastMCP server, and learns from SQL mistakes over time.

Architecture Overview

Show Code
Download diagram SVG

Key Features

• Intent Routing (LangGraph): Separates casual conversation (Chit_Chat) from analytical workflows (Database_Analysis).
• Schema-Grounded SQL & Guardrails: Inspects table schemas dynamically and blocks mutating queries (INSERT, UPDATE, DELETE, DROP, ALTER).
• Autonomous Dashboard Creation (FastMCP + Metabase): Chains custom MCP tools (list_metabase_databases, create_metabase_chart, create_metabase_dashboard) to generate SQL cards and assemble live dashboards.
• Metacognitive Self-Correction (Ollama): Captures SQL_ERROR feedback and uses a local qwen2.5-coder:3b model to distill one-line rules into Experience.txt so past mistakes are never repeated.
• Full Observability (Langfuse): Traces every graph node, LLM call, and MCP tool execution end-to-end.

Tech Stack

• Orchestration: LangGraph, LangChain
• Models: Google Gemini (Reasoning & Routing) + Ollama qwen2.5-coder:3b (Local Error Distillation)
• BI & Tooling: Metabase (Docker), FastMCP (mcp)
• Database: SQLite (chinook.db)
• Observability: Langfuse

Setup & Run

1. Clone the repository & create a virtual environment:bash
git clone https://github.com
cd metacognitive-data-analyst-agent
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
Use code with caution.
2. Configure environment variables:
Copy .env.example to .env and add your API keys:env
GOOGLE_API_KEY=your_gemini_api_key_here
DB_URI=sqlite:///chinook.db
METABASE_URL=http://localhost:3000
METABASE_API_KEY=your_metabase_api_key_here
LANGFUSE_PUBLIC_KEY=pk-lf-your-public-key
LANGFUSE_SECRET_KEY=sk-lf-your-secret-key
LANGFUSE_BASE_URL=https://langfuse.com
Use code with caution.
3. Start local services:
	• Ensure Metabase is running via Docker at http://localhost:3000.
	• Ensure Ollama is running locally with qwen2.5-coder:3b pulled (ollama run qwen2.5-coder:3b).
4. Launch the agent:bash
python agent.py
Use code with caution.
