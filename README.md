# 🧠 Metacognitive Data Analyst Agent

### An Experience-Augmented Agentic Intelligence System for Autonomous Database Analytics & Business Intelligence

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white" />
  <img src="https://img.shields.io/badge/LangGraph-Graph%20Orchestration-blueviolet?style=for-the-badge" />
  <img src="https://img.shields.io/badge/MCP-Tool%20Integration-black?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" />
  <img src="https://img.shields.io/badge/Ollama-Local%20Inference-black?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Metabase-BI%20Integration-509EE3?style=for-the-badge" />
</p>

---

## ⚡ Project Overview

The **Metacognitive Data Analyst Agent** is an LLM-driven analytical system engineered to translate natural-language business requirements into executable SQL operations, derive data-driven insights, and orchestrate interactive Business Intelligence dashboards.

The architecture combines **LangGraph's stateful workflow orchestration** with **LangChain's tool-augmented agent execution**, introducing an experience-persistence mechanism that captures SQL execution failures, synthesizes corrective heuristics, and reinjects accumulated experiences into subsequent analytical sessions.

Unlike conventional text-to-SQL implementations that treat every analytical request as an isolated execution, this system incorporates a persistent experience layer designed to reduce the recurrence of previously encountered query-generation errors.

### Core Engineering Capabilities

- 🧠 **Metacognitive Experience Acquisition:** Runtime error extraction, heuristic synthesis, and persistent experience accumulation.
- 🔄 **Contextual Experience Reinjection:** Historical corrective knowledge is dynamically incorporated into subsequent agent instructions.
- 🕸️ **Stateful Workflow Orchestration:** Conditional routing and sequential execution through LangGraph's StateGraph.
- 🛠️ **Dynamic Tool Orchestration:** Schema inspection, SQL execution, and external MCP tool invocation.
- 🗃️ **Schema-Grounded SQL Synthesis:** Database introspection prior to analytical query generation.
- 📊 **Autonomous BI Provisioning:** Metabase chart and dashboard creation through MCP-integrated tools.
- 🔍 **Execution Observability:** Langfuse callback integration for tracing agent execution.

---

## 🏗️ System Architecture

The application is structured around two architectural layers:

1. **Orchestration Layer:** Responsible for intent classification, state transitions, experience management, and execution lifecycle coordination.
2. **Agent Execution Layer:** Responsible for reasoning over database schemas, selecting tools, generating SQL, interpreting results, and invoking visualization integrations.

### 1. High-Level Architecture

```mermaid
flowchart TB
    U(["👤 User Interface / CLI"])

    subgraph ORCH["LANGGRAPH — ORCHESTRATION LAYER"]
        R["Intent Router<br/>Gemini + Pydantic"]
        D{"Intent Classification"}
        C["Chit-Chat Node"]
        L["Experience Loader"]
        I["Metacognitive Prompt Injection"]
        A["LangChain Answer Builder Agent"]
        X["Experience Extraction"]
        S["Persistent Experience Writer"]

        R --> D
        D -->|Chit_Chat| C
        D -->|Database_Analysis| L
        L --> I
        I --> A
        A --> X
        X --> S
    end

    subgraph AGENT["LANGCHAIN — AGENT EXECUTION"]
        T1["Database Schema Inspection"]
        T2["Read-Only SQL Execution"]
        T3["Metabase MCP Toolset"]

        A --> T1
        A --> T2
        A --> T3
    end

    subgraph MODELS["MODEL EXECUTION"]
        M1["Gemini<br/>Intent Classification & Analytics"]
        M2["Qwen 2.5 Coder 3B<br/>Experience Synthesis"]
    end

    subgraph DATA["EXTERNAL SYSTEMS"]
        DB[("SQL Database")]
        MB["Metabase BI Platform"]
        EXP[("Experience.txt")]
        LF["Langfuse Observability"]
    end

    U --> R
    C --> U
    S --> U

    M1 -.-> R
    M1 -.-> C
    M1 -.-> A
    M2 -.-> X

    T1 --> DB
    T2 --> DB
    T3 --> MB

    L <--> EXP
    S --> EXP

    A -.-> LF
    X -.-> LF

    style ORCH fill:#142438,stroke:#4385C5,color:#FFFFFF
    style AGENT fill:#18352D,stroke:#31A879,color:#FFFFFF
    style MODELS fill:#342A4D,stroke:#9875D5,color:#FFFFFF
    style DATA fill:#3A3020,stroke:#C89B43,color:#FFFFFF
```

### 2. Stateful Execution Lifecycle

The following diagram illustrates the actual LangGraph execution topology.

```mermaid
flowchart TD
    START(["START"]) --> ROUTER["query_router"]

    ROUTER --> DECISION{"state.intention"}

    DECISION -->|"Chit_Chat"| CHAT["chit_chat"]
    DECISION -->|"Database_Analysis"| LOAD["load_experience"]

    LOAD --> INJECT["inject_prompt"]
    INJECT --> AGENT["answer_builder_agent"]

    AGENT --> EXTRACT["extract_experience"]
    EXTRACT --> SAVE["add_experience"]

    CHAT --> END1(["END"])
    SAVE --> END2(["END"])

    style START fill:#16865B,color:#FFFFFF
    style END1 fill:#16865B,color:#FFFFFF
    style END2 fill:#16865B,color:#FFFFFF
    style AGENT fill:#254C82,color:#FFFFFF
    style EXTRACT fill:#7453A5,color:#FFFFFF
    style SAVE fill:#7453A5,color:#FFFFFF
```

**State Management:**

The application maintains a shared `AgentState` TypedDict containing:

| State Attribute | Responsibility |
|---|---|
| `messages` | Accumulated agent interaction messages |
| `experiences` | Previously persisted corrective experiences |
| `new_experience` | Newly synthesized metacognitive lesson |
| `user_query` | Original natural-language request |
| `intention` | Router classification result |

The `add_messages` reducer manages message-state updates during graph execution.

---

## 🧠 Metacognitive Experience Architecture

The central architectural differentiator is the experience-acquisition and reinjection mechanism.

Rather than relying exclusively on static system instructions, the application maintains a persistent collection of corrective heuristics derived from previous SQL execution failures.

### Experience Acquisition Pipeline

```mermaid
flowchart TD
    A["Analytical Request"] --> B["Agent Generates SQL"]
    B --> C["perform_action"]
    C --> D{"SQL Execution Result"}

    D -->|Successful| E["Analytical Result"]
    D -->|SQL_ERROR| F["Failure Context Extraction"]

    F --> G["Qwen 2.5 Coder 3B"]
    G --> H["Corrective Heuristic Synthesis"]
    H --> I["Duplicate Experience Check"]

    I --> J["Experience.txt"]
    J --> K["Persistent JSON Experience Store"]

    K -.->|Subsequent Execution| L["Experience Loading"]
    L --> M["System Prompt Augmentation"]
    M --> N["Experience-Aware Agent Execution"]

    style G fill:#62439B,color:#FFFFFF
    style H fill:#62439B,color:#FFFFFF
    style K fill:#176C54,color:#FFFFFF
```

### Internal Mechanism

**1. Failure Detection**

The `extract_experience()` function inspects accumulated messages and identifies SQL execution errors through the `SQL_ERROR` marker.

**2. Heuristic Synthesis**

The local Qwen 2.5 Coder model receives the recent conversation context and synthesizes a concise corrective instruction.

**3. Experience Persistence**

The `add_experience()` function performs duplicate checking and serializes the accumulated experience collection into `Experience.txt`.

**4. Contextual Reinjection**

During the next database-analysis request, `load_experience()` retrieves the persisted experiences.

The `inject_prompt()` function incorporates these experiences into the metacognitive system prompt before invoking the analytical agent.

> **Architectural distinction:** This mechanism implements persistent, experience-augmented prompting rather than gradient-based model training or autonomous weight optimization.

---

## 🛠️ Tool Integration & Execution Architecture

The analytical agent is provisioned with three categories of tools.

| Tool | Implementation | Operational Responsibility |
|---|---|---|
| `inspect_database` | LangChain `@tool` | Database schema introspection |
| `perform_action` | LangChain `@tool` | SQL query execution |
| Metabase MCP tools | `MultiServerMCPClient` | Dashboard and chart provisioning |

### Database Interaction

The agent follows a schema-grounded analytical procedure:

1. Invoke `inspect_database` to retrieve available table definitions.
2. Interpret the schema and map the user's analytical intent to relevant columns.
3. Synthesize an appropriate SQL `SELECT` statement.
4. Execute the statement through `perform_action`.
5. Interpret the returned records and formulate analytical insights.

The SQL execution tool includes an initial query-level restriction against common data-modification statements.

### MCP-Based Metabase Integration

The application dynamically discovers Metabase capabilities through the Model Context Protocol.

```mermaid
sequenceDiagram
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

The intended dashboard provisioning sequence is:

1. Discover the relevant Metabase database identifier.
2. Generate multiple analytical chart cards.
3. Collect the resulting card identifiers.
4. Provision a dashboard containing the generated cards.
5. Return the dashboard URL to the user.

---

## ⚙️ Technology Stack

| Layer | Technology | Implementation Role |
|---|---|---|
| Application Runtime | Python | Core execution environment |
| Agent Framework | LangChain | Tool-augmented agent construction |
| Orchestration Framework | LangGraph | Stateful graph execution |
| Primary LLM | Google Gemini | Intent routing and analytical reasoning |
| Local LLM | Qwen 2.5 Coder 3B | Corrective experience synthesis |
| Inference Runtime | Ollama | Local model execution |
| Structured Validation | Pydantic | Intent output validation |
| Database Abstraction | SQLDatabase | Schema introspection and SQL execution |
| Tool Protocol | MCP | External capability integration |
| Visualization | Metabase | Business Intelligence dashboards |
| Observability | Langfuse | Execution tracing |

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

---

## 🚀 Installation & Deployment

### Prerequisites

- Python 3.10+
- Ollama runtime
- Metabase instance with compatible MCP server
- Accessible SQL database
- Google Gemini API credentials
- Langfuse credentials (if enabling tracing)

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

### 3. Configure Environment

Create a `.env` file in the project root.

```env
DB_URI=your_database_connection_string
GOOGLE_API_KEY=your_google_api_key

LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_HOST=your_langfuse_host
```

Configure additional Metabase MCP server credentials and connection settings according to your MCP server implementation.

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

| Area | Current Implementation | Production Hardening |
|---|---|---|
| SQL Execution | SELECT-prefix and keyword checks | Read-only DB credentials and SQL AST validation |
| Database Access | SQLDatabase connection | Least-privilege database roles |
| Experience Persistence | JSON file | Transactional persistent storage |
| Error Recovery | LLM-based corrective heuristics | Bounded retries and failure classification |
| Tool Integration | MCP tool discovery | Authentication, authorization and tool allowlisting |
| Observability | Langfuse callback | Centralized logs, metrics and distributed tracing |
| State Management | LangGraph state | Persistent checkpointing and session isolation |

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

<p align="center">
  <b>From Tool-Augmented Reasoning to Experience-Augmented Intelligence.</b>
  <br/>
  <sub>Engineering agentic systems that retain corrective experiences across analytical interactions.</sub>
</p>

