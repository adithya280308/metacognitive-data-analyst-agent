# 🧠 Metacognitive Data Analyst Agent

### An Experience-Augmented Agentic Intelligence System for Autonomous Database Analytics & Business Intelligence

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/LangGraph-Graph%20Orchestration-7C3AED?style=for-the-badge](https://img.shields.io/badge/LangGraph-Graph%20Orchestration-7C3AED?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/MCP-Tool%20Integration-black?style=for-the-badge](https://img.shields.io/badge/MCP-Tool%20Integration-black?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Gemini-LLM-8E75B2?style=for-the-badge](https://img.shields.io/badge/Gemini-LLM-8E75B2?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Ollama-Local%20Inference-black?style=for-the-badge](https://img.shields.io/badge/Ollama-Local%20Inference-black?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Metabase-Business%20Intelligence-509EE3?style=for-the-badge](https://img.shields.io/badge/Metabase-Business%20Intelligence-509EE3?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Langfuse-Observability-orange?style=for-the-badge](https://img.shields.io/badge/Langfuse-Observability-orange?style=for-the-badge)" />
\</p>

---

## ⚡ Project Overview

The **Metacognitive Data Analyst Agent** is an LLM-driven analytical system engineered to translate natural-language business requirements into executable SQL operations, derive data-driven insights, and orchestrate interactive Business Intelligence dashboards.

The architecture combines **LangGraph's stateful workflow orchestration** with **LangChain's tool-augmented agent execution**, introducing a persistent experience-management mechanism that captures SQL execution failures, synthesizes corrective heuristics, and reinjects accumulated experiences into subsequent analytical sessions.

Unlike conventional text-to-SQL implementations that treat every analytical request as an isolated execution, this system incorporates an experience-persistence layer designed to reduce the recurrence of previously encountered query-generation errors.

### Core Engineering Capabilities

- 🧠 **Metacognitive Experience Acquisition:** Runtime error extraction, heuristic synthesis, and persistent experience accumulation.
- 🔄 **Contextual Experience Reinjection:** Historical corrective knowledge is dynamically incorporated into subsequent agent instructions.
- 🕸️ **Stateful Workflow Orchestration:** Conditional routing and sequential execution through LangGraph's StateGraph.
- 🛠️ **Dynamic Tool Orchestration:** Schema inspection, SQL execution, and external MCP tool invocation.
- 🗃️ **Schema-Grounded SQL Synthesis:** Database introspection before analytical query generation.
- 📊 **Autonomous BI Provisioning:** Metabase chart and dashboard creation through MCP-integrated tools.
- 🔍 **Execution Observability:** Langfuse callback integration for tracing agent execution.

---

## 🏗️ System Architecture

The application follows a modular, graph-orchestrated architecture, separating intent classification, analytical execution, model inference, and external integrations.

### 1. High-Level Architecture

```mermaid
flowchart TB

    USER(["👤 USER QUERY"])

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
        MCP["Metabase MCP Toolset"]
    end

    subgraph INFERENCE["MODEL INFERENCE"]
        direction LR
        GEMINI["Google Gemini"]
        QWEN["Qwen 2.5 Coder 3B"]
    end

    subgraph INFRASTRUCTURE["DATA & OBSERVABILITY"]
        direction LR
        DATABASE[("SQL Database")]
        EXPERIENCE[("Experience.txt")]
        METABASE["Metabase BI Platform"]
        LANGFUSE["Langfuse Tracing"]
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

    CHAT --> RESPONSE(["💬 CONVERSATIONAL RESPONSE"])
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

### 2. Stateful Execution Lifecycle

The LangGraph workflow implements conditional execution paths based on the classified user intention.

```mermaid
flowchart TD

    START(["START"])
    ROUTER["query_router"]
    DECISION{"Intent Classification"}

    CHAT["chit_chat"]

    LOAD["load_experience"]
    INJECT["inject_prompt"]
    AGENT["answer_builder_agent"]
    EXTRACT["extract_experience"]
    SAVE["add_experience"]

    END1(["END"])
    END2(["END"])

    START --> ROUTER
    ROUTER --> DECISION

    DECISION -->|Chit_Chat| CHAT
    DECISION -->|Database_Analysis| LOAD

    LOAD --> INJECT
    INJECT --> AGENT
    AGENT --> EXTRACT
    EXTRACT --> SAVE

    CHAT --> END1
    SAVE --> END2

    classDef startEnd fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A,stroke-width:2px
    classDef process fill:#F1F5F9,stroke:#64748B,color:#334155,stroke-width:1.5px
    classDef decision fill:#FCE7F3,stroke:#DB2777,color:#831843,stroke-width:2px
    classDef agent fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95,stroke-width:2px

    class START,END1,END2 startEnd
    class ROUTER,CHAT,LOAD,INJECT,EXTRACT,SAVE process
    class DECISION decision
    class AGENT agent
```

### Architecture Responsibilities

| Architectural Layer     | Responsibility                                                                |
| ----------------------- | ----------------------------------------------------------------------------- |
| LangGraph Orchestration | Conditional routing, state transitions, experience lifecycle                  |
| LangChain Agent         | Autonomous tool selection and analytical execution                            |
| Model Inference         | Intent classification, analytical reasoning, experience synthesis             |
| Tool Execution          | Schema introspection, SQL execution, MCP integration                          |
| Infrastructure          | Database connectivity, experience persistence, BI provisioning, observability |

### State Management

The graph maintains a shared `AgentState` TypedDict containing:

| Attribute        | Responsibility                              |
| ---------------- | ------------------------------------------- |
| `messages`       | Conversation and agent execution messages   |
| `experiences`    | Previously persisted corrective experiences |
| `new_experience` | Newly synthesized experience                |
| `user_query`     | Original natural-language request           |
| `intention`      | Classified interaction category             |

The `add_messages` reducer manages message-state updates during graph execution.

---

## 🧠 Metacognitive Experience Management

The central architectural differentiator is the experience-acquisition and reinjection mechanism.

Rather than relying exclusively on static system instructions, the application maintains a persistent collection of corrective heuristics derived from previous SQL execution failures.

### Experience Management Lifecycle

1. **Failure Detection:** The `extract_experience()` function inspects accumulated messages and identifies SQL execution errors through the `SQL_ERROR` marker.
2. **Heuristic Synthesis:** The local Qwen 2.5 Coder model analyzes recent conversation context and generates a concise corrective instruction.
3. **Experience Persistence:** The `add_experience()` function performs duplicate checking and serializes the accumulated experiences into `Experience.txt` using JSON.
4. **Contextual Reinjection:** During subsequent database-analysis requests, `load_experience()` retrieves historical experiences.
5. **Prompt Augmentation:** The `inject_prompt()` function incorporates the retrieved experiences into the metacognitive system prompt before agent execution.

> **Technical distinction:** This mechanism implements persistent, experience-augmented prompting rather than gradient-based model training or autonomous weight optimization.

---

## 🛠️ Tool Integration & Execution Architecture

The analytical agent is provisioned with three categories of tools.

| Tool               | Implementation         | Operational Responsibility       |
| ------------------ | ---------------------- | -------------------------------- |
| `inspect_database` | LangChain `@tool`      | Database schema introspection    |
| `perform_action`   | LangChain `@tool`      | SQL query execution              |
| Metabase MCP tools | `MultiServerMCPClient` | Dashboard and chart provisioning |

### Database Interaction

The agent follows a schema-grounded analytical procedure:

1. Invoke `inspect_database` to retrieve available table definitions.
2. Interpret the schema and map the user's analytical intent to relevant columns.
3. Synthesize an appropriate SQL `SELECT` statement.
4. Execute the statement through `perform_action`.
5. Interpret the returned records and formulate analytical insights.

The SQL execution tool implements an initial query-level restriction against common data-modification statements.

### MCP-Based Metabase Integration

The application dynamically discovers Metabase capabilities through the Model Context Protocol.

```mermaid
sequenceDiagram
    autonumber

    participant A as LangChain Agent
    participant M as MCP Client
    participant S as Metabase MCP Server
    participant B as Metabase

    A->>M: Request available tools
    M->>S: Initialize MCP connection
    S-->>M: Advertise tool definitions
    M-->>A: Return discovered toolset

    A->>S: list_metabase_databases
    S->>B: Retrieve database metadata
    B-->>S: Database information
    S-->>A: database_id

    loop Chart Provisioning
        A->>S: create_metabase_chart
        S->>B: Execute chart creation
        B-->>S: card_id
        S-->>A: Return card identifier
    end

    A->>S: create_metabase_dashboard
    S->>B: Provision dashboard
    B-->>S: Dashboard information
    S-->>A: Dashboard URL
```

The intended dashboard-provisioning sequence is:

1. Discover the relevant Metabase database identifier.
2. Generate multiple analytical chart cards.
3. Collect the resulting card identifiers.
4. Provision a dashboard containing the generated cards.
5. Return the dashboard URL to the user.

---

## ⚙️ Technology Stack

| Layer                   | Technology        | Implementation Role                     |
| ----------------------- | ----------------- | --------------------------------------- |
| Application Runtime     | Python            | Core execution environment              |
| Agent Framework         | LangChain         | Tool-augmented agent construction       |
| Orchestration Framework | LangGraph         | Stateful graph execution                |
| Primary LLM             | Google Gemini     | Intent routing and analytical reasoning |
| Local LLM               | Qwen 2.5 Coder 3B | Corrective experience synthesis         |
| Inference Runtime       | Ollama            | Local model execution                   |
| Structured Validation   | Pydantic          | Intent output validation                |
| Database Abstraction    | SQLDatabase       | Schema introspection and SQL execution  |
| Tool Protocol           | MCP               | External capability integration         |
| Visualization           | Metabase          | Business Intelligence dashboards        |
| Observability           | Langfuse          | Execution tracing                       |

---

## 📁 Repository Structure

```text
Metacognitive-Data-Analyst/
│
├── main.py
│   ├── AgentState
│   ├── Route_Decision
│   ├── Query Router
│   ├── Experience Management
│   ├── SQL Tools
│   ├── Metacognitive Prompt
│   └── LangGraph Workflow
│
├── metabase_mcp_server.py
│   └── MCP Server Integration
│
├── Experience.txt
│   └── Persistent Experience Store
│
├── .env
│   └── Environment Configuration
│
├── .gitignore
│
└── README.md
```

*Adjust filenames to match the actual repository structure.*

---

## 🚀 Installation & Configuration

### Prerequisites

- Python 3.10+
- Ollama runtime
- Metabase instance with a compatible MCP server
- Accessible SQL database
- Google Gemini API credentials
- Langfuse credentials (for tracing)

### 1. Clone Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd Metacognitive-Data-Analyst
```

### 2. Install Dependencies

```bash
pip install langchain langgraph langchain-core
pip install langchain-google-genai langchain-ollama
pip install langchain-community langchain-mcp-adapters
pip install python-dotenv pydantic langfuse
```

### 3. Configure Environment Variables

Create a `.env` file in the project root.

```env
DB_URI=your_database_connection_string
GOOGLE_API_KEY=your_google_api_key

METABASE_URL=your_metabase_mcp_url
METABASE_API_KEY=your_metabase_api_key

LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_HOST=your_langfuse_host
```

Configure additional Metabase MCP server credentials according to your MCP server implementation.

### 4. Initialize Local Inference

```bash
ollama pull qwen2.5-coder:3b
```

Ensure the Ollama service is running and the model is accessible.

### 5. Launch the Application

```bash
python main.py
```

Expected initialization message:

```text
Metacognitive Data Analyst Ready! (Type 'exit' to stop)
```

---

## 🔐 Security & Reliability Considerations

The current implementation incorporates an initial query-level restriction for analytical SQL execution. Production deployment requires additional enforcement boundaries.

| Area                   | Current Implementation           | Production Hardening                                |
| ---------------------- | -------------------------------- | --------------------------------------------------- |
| SQL Execution          | SELECT-prefix and keyword checks | Read-only DB credentials and SQL AST validation     |
| Database Access        | SQLDatabase connection           | Least-privilege database roles                      |
| Experience Persistence | JSON file                        | Transactional persistent storage                    |
| Error Recovery         | LLM-based corrective heuristics  | Bounded retries and failure classification          |
| Tool Integration       | MCP tool discovery               | Authentication, authorization and tool allowlisting |
| Observability          | Langfuse callback                | Centralized logs, metrics and distributed tracing   |
| State Management       | LangGraph state                  | Persistent checkpointing and session isolation      |

⚠️ The current SQL keyword filter is not a complete SQL security boundary. Read-only database permissions and independent query validation are necessary before exposing the application to untrusted users.

---

## 🗺️ Engineering Roadmap

The following capabilities represent potential extensions beyond the current implementation.

- [ ] 🗄️ Replace JSON experience storage with persistent database-backed memory.
- [ ] 🔎 Implement semantic experience retrieval.
- [ ] 🛡️ Introduce SQL AST validation and database-level authorization.
- [ ] 🔁 Implement bounded execution retries and structured error classification.
- [ ] 📈 Introduce analytical response evaluation and query-quality metrics.
- [ ] 🧩 Extend the architecture into specialized multi-agent analytical workflows.
- [ ] 🌐 Expose the application through FastAPI.
- [ ] 🐳 Containerize services using Docker.
- [ ] ☁️ Implement production deployment with centralized observability.

---

## 💡 Core Engineering Concepts

This project explores the intersection of:

- Metacognitive Agent Architectures
- Experience-Augmented Reasoning
- Stateful Graph-Based Orchestration
- LLM Function and Tool Calling
- Natural Language-to-SQL Translation
- Runtime Error Analysis and Recovery
- Model Context Protocol
- Automated Business Intelligence Provisioning
- Persistent Context Management
- AI Application Observability

---

## 👨‍💻 Author

**Adithya**

AI Engineering | Agentic AI | LLM Systems | Multi-Agent Architectures

---

\<p align="center">   \<b>From Tool-Augmented Reasoning to Experience-Augmented Intelligence.\</b>   \<br/>   \<sub>Engineering agentic systems that retain corrective experiences across analytical interactions.\</sub> \</p>
