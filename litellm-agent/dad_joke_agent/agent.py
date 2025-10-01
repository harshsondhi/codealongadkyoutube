import os
import random

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

model = LiteLlm(

    api_key=os.getenv("OPENROUTER_API_KEY"),
    model="openrouter/openai/gpt-4.1",
)

def get_dad_joke():
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "Why don't skeletons fight each other? They don't have the guts.",
        "What do you call fake spaghetti? An impasta!",
        "Why did the bicycle fall over? Because it was two-tired!",
    ]
    return random.choice(jokes)


root_agent = Agent(
    name="dad_joke_agent",
    model=model,
    description="An agent that tells dad jokes.",
    instruction="""
    You are a dad joke agent. Your job is to tell dad jokes to the user.
    When the user asks for a joke, respond with a dad joke.
    """,
    tools=[get_dad_joke],
)