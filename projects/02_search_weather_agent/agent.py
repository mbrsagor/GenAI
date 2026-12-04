import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from tools import ALL_TOOLS

load_dotenv()

MODEL = os.getenv("MODEL")

def get_agent():
    """Get Agent with google search and weather search abilities."""
    return create_agent(
        model=ChatGroq(model=MODEL),
        tools=ALL_TOOLS,
        system_prompt=(
            "You are a research assistant with google search and weather tools.\n"
            "Use 'google_search' for quick search on google "
            "structured scrapes, and Agent API V2 (start → status → result) "
            "for deep research that may take several minutes."
            "If you is looking for weather details like temperature, humidity, wind speed, etc."
            "Then call the 'weather_tool' with the city name to get the latest weather information in real time."
        ),
    )


# agent = get_agent()
# while True:
#     query = input("User: ")
#     if query.lower() in ["exit", "quit"]:
#         print("Exiting the agent. Goodbye!")
#         break
    
#     response = agent.invoke(
#         {"messages": [{"role": "user", "content": query}]}
#     )
    
#     answer = response["messages"][-1].content
#     print(f"AI: {answer}")
