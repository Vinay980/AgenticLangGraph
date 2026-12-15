# AgenticLangGraph

Hands-on notebooks and examples exploring agentic workflows built with **LangGraph**, **LangChain**, **Groq**, **Tavily**, and **LangSmith**.

## Project Structure

- `1-BasicChatbot/1-BasicChatbot.ipynb` — Basic LangGraph chatbot using the Graph API, tool binding, ReAct agent architecture, memory persistence, and streaming.
- `2-HumanAssistance/humanintheloop.ipynb` — Human-in-the-loop workflows with interrupts and state resumption.
- `3-Debugging/` — LangSmith tracing and LangGraph Studio debugging setup:
  - `debugging.ipynb` — Tool-calling graph with LangSmith tracing enabled.
  - `agent.py` — Standalone graph module exposing `tool_agent`.
  - `langgraph.json` — LangGraph CLI / Studio configuration.
- `4-Agents/multiaiagent.ipynb` — Multi-agent architectures, including simple multi-agent routing and supervisor-coordinated multi-AI agent workflows.
- `src/agenticlanggraph/` — Python package entry point.

## Prerequisites

- Python `>=3.14` (see `.python-version`)
- API keys in a `.env` file at the repository root:
  - `GROQ_API_KEY`
  - `TAVILY_API_KEY`
  - `LANGCHAIN_API_KEY` (for LangSmith tracing)

## Setup

Using `uv` (recommended):

```bash
uv sync
```

Or using `pip`:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the root directory (you can copy `.env.example`) with your keys:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key
```

## Running LangGraph Studio (Debugging Example)

```bash
cd 3-Debugging
langgraph dev
```
