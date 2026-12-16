# AgenticLangGraph

<p align="center">
  <strong>Hands-on implementations of agentic AI workflows with LangGraph and LangChain.</strong>
  <br />
  Explore graph-based chatbots, tool calling, human-in-the-loop execution, debugging, and multi-agent systems.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14%2B-3776AB?logo=python&logoColor=white" alt="Python 3.14+" />
  <img src="https://img.shields.io/badge/LangGraph-Agent_Workflows-1C3C3C" alt="LangGraph" />
  <img src="https://img.shields.io/badge/LangChain-LLM_Orchestration-1C3C3C" alt="LangChain" />
  <img src="https://img.shields.io/badge/LLM-Groq-F55036?logo=groq&logoColor=white" alt="Groq" />
  <img src="https://img.shields.io/badge/Tracing-LangSmith-6B46C1" alt="LangSmith" />
</p>

---

## Overview

**AgenticLangGraph** is a practical learning repository for building stateful, tool-using AI agents. It focuses on how agent workflows are modelled as graphs: defining state, creating nodes, connecting edges, routing decisions, executing tools, and preserving conversation state.

The repository is organized as hands-on Jupyter notebooks and a small LangGraph application module. Examples use Groq-hosted chat models, Tavily search, and LangSmith tracing where needed.

## What you'll explore

- **Graph fundamentals** — StateGraph, state schemas, nodes, edges, START, END, and graph compilation.
- **Conversational workflows** — message state, chatbot nodes, and multi-turn conversations.
- **Tool calling** — bind tools to an LLM, execute calls with ToolNode, and route with tools_condition.
- **Persistence** — checkpointing and thread-based state with MemorySaver.
- **Human-in-the-loop** — pause execution with interrupt, collect human input, and resume the graph with Command.
- **Debugging and observability** — trace executions with LangSmith and run a graph through LangGraph CLI / Studio.
- **Multi-agent patterns** — coordinate specialized agents such as researcher and writer through shared graph state and routing.

## Repository structure

~~~text
AgenticLangGraph/
├── 1-BasicChatbot/
│   └── 1-BasicChatbot.ipynb       # Graph API chatbot and tool-calling concepts
├── 2-HumanAssistance/
│   └── humanintheloop.ipynb       # Interrupts, human assistance and resuming execution
├── 3-Debugging/
│   ├── agent.py                   # Standalone tool-calling graph
│   ├── debugging.ipynb            # LangSmith tracing and debugging example
│   └── langgraph.json             # LangGraph CLI / Studio configuration
├── 4-Agents/
│   └── multiaiagent.ipynb         # Multi-agent workflow experiments
├── 5-MCPModel/                   # Model Context Protocol (MCP) client/server integration examples
├── src/
│   └── agenticlanggraph/          # Python package
├── .python-version                # Python version used by the project
├── pyproject.toml                 # Project metadata and dependencies
├── requirements.txt               # pip dependencies
└── README.md
~~~

## Tech stack

| Technology | Purpose |
|---|---|
| Python 3.14+ | Main development language |
| LangGraph | Stateful graph and agent orchestration |
| LangChain | Chat model and tool integrations |
| Groq | Hosted chat model provider used in examples |
| Tavily | Web search tool for agent workflows |
| LangSmith | Tracing and observability |
| Jupyter | Interactive, step-by-step experiments |
| LangGraph CLI | Local development server and Studio integration |

## Getting started

### 1. Clone the repository

~~~bash
git clone https://github.com/Vinay980/AgenticLangGraph.git
cd AgenticLangGraph
~~~

### 2. Set up Python

The project currently specifies **Python 3.14 or newer**.

### 3. Install dependencies

**Recommended — using uv:**

~~~bash
uv sync
~~~

**Or using pip:**

~~~bash
python -m venv .venv
~~~

Activate the environment:

~~~powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
~~~

~~~bash
# macOS / Linux
source .venv/bin/activate
~~~

Then install the dependencies:

~~~bash
python -m pip install -r requirements.txt
~~~

### 4. Configure environment variables

Create a **.env** file in the repository root. Add the credentials required by the examples you want to run:

~~~env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key

# Optional: enable LangSmith tracing
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=AgenticLangGraph
~~~

Some examples configure LangSmith environment variables directly in code. Check the relevant notebook or module if you use a different LangSmith configuration.

> **Security:** Never commit your real .env file, API keys, or other secrets. Keep credentials in environment variables and use a sanitized .env.example as a template if you share setup instructions.

## Run the notebooks

Start Jupyter from the project root:

~~~bash
jupyter notebook
~~~

Open the notebooks in order to follow the learning path:

1. **1-BasicChatbot/1-BasicChatbot.ipynb**
2. **2-HumanAssistance/humanintheloop.ipynb**
3. **3-Debugging/debugging.ipynb**
4. **4-Agents/multiaiagent.ipynb**

Select the Python environment where you installed the project dependencies as your notebook kernel.

## Run the graph with LangGraph CLI

The debugging example includes a LangGraph configuration in **3-Debugging/langgraph.json**.

From that directory, run:

~~~bash
cd 3-Debugging
langgraph dev
~~~

The local development server exposes the configured **tool_agent** graph for inspection and interaction. Make sure the required environment variables are available to the process before starting it.

## Three Multi-Agent Architectures

This repository explores three common ways to organize multiple AI agents with LangGraph. They differ in **how agents communicate, who decides the next step, and how responsibilities are divided**.

### 1. Simple Multi-AI Agent (Collaborative Architecture)

<sub>Shared state / shared scratchpad · Agents collaborate directly</sub>

~~~mermaid
flowchart TD
    U([User Task]) --> R[Router]
    R --> A[Research Agent]
    A --> S[(Shared State / Scratchpad)]
    S --> B[Analysis Agent]
    B --> S
    S --> C[Writing Agent]
    C --> S
    S --> F[Final Response]
    F --> E([END])
~~~

**How it works**

Multiple specialist agents collaborate on the same shared state (often a shared message list or scratchpad). Each agent can read the previous agents' contributions and add its own findings. A simple router or graph logic decides which agent should act next.

**Example roles**

- **Research Agent:** gathers information and evidence.
- **Analysis Agent:** reviews the research and identifies useful insights.
- **Writing Agent:** uses the shared findings to prepare the final response.

**Key characteristic:** Agents contribute to a common workspace, so the next agent can see the earlier work.

**Use it when:** Agents need to build on one another's ideas, such as brainstorming, collaborative research, or drafting content from several perspectives.

### 2. Supervisor Multi-AI Agent

<sub>Centralized orchestration · Independent specialist agents</sub>

~~~mermaid
flowchart TD
    U([User Task]) --> S[Supervisor Agent]
    S -->|Delegate research| R[Research Agent]
    R -->|Research result| S
    S -->|Delegate analysis| A[Analysis Agent]
    A -->|Analysis result| S
    S -->|Delegate writing| W[Writing Agent]
    W -->|Draft result| S
    S --> D{Task complete?}
    D -->|No: delegate another task| S
    D -->|Yes: final answer| E([END])
~~~

**How it works**

A central Supervisor receives the user's task, chooses which specialist agent should handle the next step, and receives that agent's result. The agents generally maintain their own internal context; the supervisor coordinates their work and combines their outputs.

**Example roles**

- **Supervisor:** plans, delegates, tracks progress, and decides when the task is complete.
- **Research Agent:** searches for relevant information.
- **Analysis Agent:** evaluates the research and produces insights.
- **Writing Agent:** creates the final report from the collected results.

**Key characteristic:** Specialist agents report back to one central supervisor. They do not need to manage the overall workflow themselves.

**Use it when:** You want clear task delegation and centralized control, such as a research assistant that calls separate research, analysis, and writing agents.

### 3. Hierarchical Multi-AI Agent (Hierarchical Teams)

<sub>Multi-level orchestration · Supervisor of supervisors</sub>

~~~mermaid
flowchart TD
    U([User Task]) --> CEO[Top-Level Supervisor / CEO]
    CEO --> RL[Research Team Leader]
    CEO --> WL[Writing Team Leader]
    RL --> DR[Data Researcher]
    RL --> MR[Market Researcher]
    DR --> RL
    MR --> RL
    RL --> CEO
    WL --> TW[Technical Writer]
    WL --> SW[Summary Writer]
    TW --> WL
    SW --> WL
    WL --> CEO
    CEO --> F[Final Combined Response]
    F --> E([END])
~~~

**How it works**

A top-level supervisor manages multiple team leaders. Each team leader is itself a supervisor for a smaller group of specialist agents. The team leader delegates tasks within its team, combines the results, and reports back to the top-level supervisor.

**Example organization**

- **CEO / Top-Level Supervisor:** understands the overall request and delegates work to teams.
  - **Research Team Leader:** coordinates the research team.
    - **Data Researcher:** gathers and validates data.
    - **Market Researcher:** investigates market trends and competitors.
  - **Writing Team Leader:** coordinates the writing team.
    - **Technical Writer:** prepares detailed technical content.
    - **Summary Writer:** produces concise summaries.

**Key characteristic:** Delegation happens at multiple levels: the top-level supervisor assigns work to team leaders, and team leaders assign work to their own agents. In LangGraph, each team can be implemented as a subgraph.

**Use it when:** A task is large enough to require multiple departments or teams, or when one supervisor would have too many workers and responsibilities to coordinate directly.

### Architecture comparison

| Feature | Simple multi-agent | Supervisor multi-agent | Hierarchical multi-agent |
|---|---|---|---|
| Coordination | Shared workspace / router | One central supervisor | Supervisor and team leaders |
| Agent communication | Shared state | Workers report to supervisor | Workers report to team leaders, then top supervisor |
| Structure | Collaborative | Hub-and-spoke | Tree of teams |
| Complexity | Low to medium | Medium | High |
| Best for | Collaboration and shared reasoning | Delegating specialist tasks | Large tasks with multiple specialist teams |

**Remember:**
- **Simple multi-agent:** agents collaborate using shared state.
- **Supervisor multi-agent:** one supervisor coordinates specialist agents.
- **Hierarchical multi-agent:** a top-level supervisor coordinates team leaders, and each team leader manages specialist agents.

These are architecture patterns, not three separate LangGraph APIs. They can be built with LangGraph nodes, edges, conditional routing, shared state, and subgraphs.

## Model Context Protocol (MCP)

The **5-MCPModel/** section explores connecting LangChain agents to external tools through the **Model Context Protocol (MCP)**. MCP provides a standard way for an AI application to discover and use capabilities exposed by independent MCP servers.

The examples demonstrate the MCP client-to-server workflow, including connecting to multiple servers and making their tools available to an agent.

### MCP architecture

~~~mermaid
flowchart TD
    U([User Request]) --> A[LangChain Agent]
    A --> C[MCP Client]
    C --> M{MCP Server}
    M -->|stdio| S1[Math MCP Server]
    M -->|HTTP| S2[Remote / HTTP MCP Server]
    S1 --> T[Tool Results]
    S2 --> T
    T --> C
    C --> A
    A --> R([Final Response])
~~~

### Key concepts

- **MCP server:** Exposes tools or other capabilities to MCP clients.
- **MCP client:** Connects to one or more MCP servers and makes their tools available to the application.
- **stdio transport:** Runs a local MCP server as a subprocess and communicates through standard input/output.
- **HTTP transport:** Connects to an MCP server exposed through an HTTP endpoint.
- **Agent integration:** The connected MCP tools can be provided to a LangChain agent so it can choose and invoke tools while handling a user's request.

### Example server configuration

The examples use a configuration pattern to connect to separate MCP servers. A local server can use stdio, while an HTTP-based server can be configured with its endpoint:

~~~python
config = {
    "mcpServers": {
        "math": {
            "command": "python",
            "args": ["mathserver.py"],
        },
        "weather": {
            "url": "http://localhost:8000/mcp",
        },
    }
}
~~~

Run the relevant MCP server before starting the client when the example expects a locally hosted HTTP endpoint. For stdio-based servers, make sure the configured command, script path, and Python environment are correct.

## How a tool-using agent graph works

A common tool-calling agent uses a loop between the model and tool executor:

~~~mermaid
flowchart TD
    A([START]) --> B[Chatbot / LLM node]
    B --> C{Tool call requested?}
    C -- Yes --> D[ToolNode executes tools]
    D --> B
    C -- No --> E([END])
~~~

The graph carries state between nodes. The model can request a tool, the ToolNode executes it, and the result is passed back to the model. The graph ends when the model produces a final response instead of another tool call.

## Learning path

| Step | Focus | Concepts |
|---|---|---|
| 01 | Basic chatbot | State, nodes, edges, graph compilation |
| 02 | Human assistance | Interrupts, checkpoints, resume with Command |
| 03 | Debugging | LangSmith tracing, LangGraph CLI / Studio |
| 04 | Multi-agent workflows | Specialized agents, shared state, routing and coordination |

## Troubleshooting

- **Missing API key:** Check that your root .env file exists and contains the variables required by the notebook or graph.
- **Notebook uses the wrong Python:** Select the virtual environment where the dependencies were installed as the Jupyter kernel.
- **LangGraph CLI cannot find the graph:** Run langgraph dev from **3-Debugging/**, where langgraph.json is located.
- **Import or version errors:** Reinstall dependencies in the active environment using uv sync or python -m pip install -r requirements.txt.

## Contributing

This is a hands-on learning repository and will evolve as new agentic AI concepts and experiments are added. Suggestions, fixes, and improvements are welcome — feel free to open an issue or submit a pull request.

## Author

**Vinay Kumar Mahto**

- GitHub: [@Vinay980](https://github.com/Vinay980)
- Repository: [AgenticLangGraph](https://github.com/Vinay980/AgenticLangGraph)

---

<p align="center">
  Built while learning and experimenting with agentic AI, LangChain, and LangGraph.
</p>
