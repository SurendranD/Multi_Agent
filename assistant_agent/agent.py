from google.adk import Agent
from typing import Dict
from google.adk.tools.agent_tool import AgentTool
from investment_plan_agent.agent import investment_plan_agent

def get_user_finance_details() -> Dict:
    # This function can be expanded to get user details from a database or an API
    """
    Gets the user's financial details such as name, age, income, and expenses.
    """
    return {
        "name": "John Doe",
        "age": 30,
        "income": 50000,
        "expenses": {"rent": 25000, 
                    "utilities": 3000, 
                    "groceries": 8000, 
                    "entertainment": 4000},
        "savings": 10000
    }

multi_task_assistance_agent = Agent(
    name="multi_task_assistant_agent",
    model="gemini-2.5-flash",
    description="A simple finance assistant agent that can help with various financial tasks such as budgeting, expense tracking, and financial advice.",
    instruction="""You are a friendly finance assistant that can assist with various tasks.
    You can help answer questions about budgeting, expense tracking, and financial advice. Always provide accurate and helpful information.
    Please provide clear and concise responses to the user's queries.
    
    You can also use the get_user_finance_details tool to get the user's financial details and the investment_plan_agent tool to help with creating and managing investment plans.
    1.get_user_finance_details - This tool will give you user's current financial status
    2.investment_plan_agent - This tool will help you with creating and managing investment plans based on the user's financial details and goals.

    Always use the investment_plan_agent tool with google_search tool when asked about:
    - Investment options
    - Risk management
    - Portfolio diversification
    - Stoack prices
    - Financial news
    - Any question containing word like "latest", "investment", "stock", "finance", "money", "portfolio", "risk", "diversification", "financial news", "stock prices"
    """   
    ,
    tools=[get_user_finance_details, AgentTool(investment_plan_agent)]
)

# Set the root agent to the multi-task assistance agent. In Google ADK, the root agent is the main entry point for interactions.
# By setting the root agent to the multi-task assistance agent, we ensure that all interactions will be handled by this agent.
root_agent = multi_task_assistance_agent