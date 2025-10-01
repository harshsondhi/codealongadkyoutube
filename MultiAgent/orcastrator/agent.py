from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool


# from .subagents.funnyAgent.agent import root_agent as funny_agent
from .subagents.newsAgent.agent import newsAgent
from .subagents.funnyAgent.agent import funnyAgent
from .subagents.stockAgent.agent import stockAgent

#from .subagents.stockAgent.agent import root_agent as stock_agent

from .tools.tools import (
    get_current_time,
)


root_agent = Agent(
    name="orcastrator",
    description="An orchestrator agent that manages multiple specialized sub-agents to handle user requests.",
    model="gemini-2.0-flash",
    instruction=""" 
    You are a manager agent that is responsible for overseeing the work of the other agents.

    Always delegate the task to the appropriate agent. Use your best judgement 
    to determine which agent to delegate to.

    You are responsible for delegating tasks to the following agent:
    - stock_analyst
    - funny_nerd

    You also have access to the following tools:
    - news_analyst
    - get_current_time
    """,
    sub_agents=[
        funnyAgent,
        stockAgent,
    ],
    tools=[
        AgentTool(
            newsAgent,
        ),
        get_current_time,
    ],
)