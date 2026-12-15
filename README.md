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

## How a LangGraph workflow fits together

A typical tool-using workflow follows this pattern:

~~~mermaid
flowchart TD
    A([Start]) --> B[Chatbot / LLM node]
    B --> C{Tool call requested?}
    C -- Yes --> D[ToolNode executes tools]
    D --> B
    C -- No --> E([End])
~~~

The graph carries state between nodes. Conditional edges decide what happens next, while checkpointers can preserve state across interactions.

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
