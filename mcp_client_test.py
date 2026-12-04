
import os 
import sys
from pathlib import Path 
import asyncio
import certifi 
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import Chatgroq 


os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

#  load the env variable
load_dotenv()


TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
# AVIATION_STACK_API_KEY = os.getenv("AVIATIONSTACK_API_KEY")
# OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
# GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# Automatically find the current project folder.
# This replaces the hard-coded Windows paths.
# PROJECT_DIR = Path(__file__).resolve().parent
# WEATHER_SERVER_PATH = PROJECT_DIR / "custom_weather_mcp_server.py"


# # Preserve the complete Windows environment when starting
# # local stdio MCP servers.
# AVIATION_ENV = os.environ.copy()
# AVIATION_ENV["AVIATION_STACK_API_KEY"] = (
#     AVIATION_STACK_API_KEY or ""
# )

# WEATHER_ENV = os.environ.copy()
# WEATHER_ENV["OPENWEATHER_API_KEY"] = (
#     OPENWEATHER_API_KEY or ""
# )


# ==========================================
# LLM
# ==========================================

# llm = ChatGroq(
#     model="llama-3.3-70b-versatile",
#     api_key=GROQ_API_KEY
# )


client = MultiServerMCPClient(
    {
        "tavily" : {
            "transport" : "streamable_http",
            "url" : (
                    "https://mcp.tavily.com/mcp/"
                        f"?tavilyApiKey={TAVILY_API_KEY}"

            )
        },




    }
)



async def get_all_tools():
    tools = await client.get_tools()
    print("\nAvailable MCP Tools:\n")

    for tool in tools:
        print(tool.name)


# This retuns tavily_search tool object
tavily_search_tool = None

async def get_tavily_search_tool():
    global tavily_search_tool
    if tavily_search_tool is not None:
        return

    tools = await client.get_tools()
    print("\nAvailable MCP Tools:")

    for tool in tools:
        print(tool.name)

    tavily_search_tool = next(
        tool
        for tool in tools
        if tool.name == "tavily_search"
    )

#This function can be used to call the tavily_search tool with a query in backend.py

async def tavily_mcp_search(query: str):
    await get_tavily_search_tool()
    result = await tavily_search_tool.ainvoke(
        {
            "query" : query 
        }
    )
    print(result)
    return result 





























