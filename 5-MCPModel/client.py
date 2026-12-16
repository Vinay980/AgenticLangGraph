
from langchain.mcp import MCPAdapter
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio


async def main():

    config = {
        "mcpServers": {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
            }
        }
    }

    model = ChatGroq(model="openai/gpt-oss-20b")

    async with MCPAdapter(config) as adapter:
        tools = await adapter.list_tools()

        agent = create_agent(model, tools)

        math_response = await agent.ainvoke({
            "messages": [
                {
                    "role": "user",
                    "content": "What's (3 + 8) * 3?"
                }
            ]
        })

        print("Math response:", math_response["messages"][-1].content)

        weather_response = await agent.ainvoke({
            "messages": [
                {
                    "role": "user",
                    "content": "What's the weather in bangalore?"
                }
            ]
        })

        print("weather:", weather_response["messages"][-1].content)

asyncio.run(main())
