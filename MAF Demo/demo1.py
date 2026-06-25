# --- MICROSOFT AGENT FRAMEWORK LOCAL DEMO ---
import os, asyncio
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def calculate_discount(total_amount: int) -> str:
    """Calculates a 10% student discount if total is over $100."""
    if total_amount > 100:
        return f"Discount Applied! Final price is ${total_amount * 0.9}"
    return f"No discount. Total is ${total_amount}"

provider = FoundryChatClient(
    project_endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
    model="Phi-4-mini-reasoning",
    credential=AzureCliCredential()
)
local_agent = provider.as_agent(
    name="LocalCartAgent",
    instructions="You are a local checkout assistant. Help calculate totals.",
    tools=[calculate_discount]
)

async def main():
    session = local_agent.create_session() # 🌟 RAM එකේ මතකය හැදේ
    
    # Turn 1
    r1 = await local_agent.run("I want to buy a Laptop Bag for $45 and a Gaming Mouse for $65.", session=session)
    print(f"Agent: {r1}\n") # ඌ $110යි කියලා එකතු කරලා මතක තියාගන්නවා
    
    # Turn 2 (Advanced Memory Check)
    r2 = await local_agent.run("Can you check if I qualify for any discount on these items?", session=session)
    print(f"Agent: {r2}") # ඌ ලෝකල් සෙෂන් එකෙන් $110 මතක් කරගෙන ටූල් එක කෝල් කරනවා

# asyncio.run(main())