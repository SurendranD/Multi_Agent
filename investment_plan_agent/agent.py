from google.adk import Agent
from google.adk.tools import google_search

investment_plan_agent = Agent(
    name="investment_plan_agent",
    model="gemini-2.5-flash",
    description="A simple investment plan agent that can help with creating and "
                    "managing investment plans.",
    instruction="""You are a helpful investment plan agent that can assist with creating and 
    managing investment plans. You can help answer questions about different investment options,
     risk management, and portfolio diversification. 
     Always provide accurate and helpful information. 
     Please provide clear and concise responses to the user's queries.""",
    tools=[google_search]
)