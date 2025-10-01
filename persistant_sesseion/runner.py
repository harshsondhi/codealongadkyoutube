import asyncio
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import DatabaseSessionService
from persistant_agent.agent import memory_agent
from harshUtil import call_agent_async


load_dotenv()
db_url = "sqlite:///./my_agent_data_1.db"
session_service = DatabaseSessionService(db_url)



initial_state = {

    "user_name": 'Harsh Sondhi',
    "reminders": [],
}


async def main_sync():
    # Create a NEW session
    APP_NAME = "Persistent Agent"
    USER_ID = "harsh_sondhi"
    
    existing_sessions = session_service.list_sessions(
        app_name=APP_NAME, user_id=USER_ID
    )
    
    if existing_sessions and len(existing_sessions.sessions) > 0:
        SESSION_ID = existing_sessions.sessions[0].id
        print("USING EXISTING SESSION:")
    else:
        new_session = session_service.create_session(
            app_name=APP_NAME,
            user_id=USER_ID,
            state=initial_state,
        )
        SESSION_ID = new_session.id
        print(f"Created new session: {SESSION_ID}")
        
    runner = Runner(
        agent=memory_agent,
        app_name=APP_NAME,
        session_service=session_service,
    )
    
    print("\nWelcome to Memory Agent Chat!")
    print("Your reminders will be remembered across conversations.")
    print("Type 'exit' or 'quit' to end the conversation.\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting chat. Goodbye!")
            break
        
        await call_agent_async(runner, USER_ID, SESSION_ID, user_input)
        
        
if __name__ == "__main__":
    asyncio.run(main_sync())