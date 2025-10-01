from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent =Agent(
    name="tool_agent",
    model="gemini-2.0-flash",
    description="An agent that uses tools to assist the user.",
    instruction="""
    You are a helpful assistant that can use tools to assist the user:
    -google_search: Use this tool to search the web for information.
    """,
    tools=[google_search],
)