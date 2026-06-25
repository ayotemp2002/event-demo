import os
import asyncio
# 'agent-framework' සහ 'azure-ai-projects' පැකේජ් මේකට අවශ්‍යයි
from typing import Annotated
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# =========================================================
# 1. THE TOOLS (ගෙදර උපකරණ පාලනය කරන සරල Functions)
# =========================================================
@tool(approval_mode="never_require")
def control_home_appliance(
    appliance: Annotated[str, "The appliance to control, e.g., 'Living Room Light', 'Kitchen Fan'"],
    action: Annotated[str, "The action to perform, either 'ON' or 'OFF'"]
) -> str:
    """Turns a specific smart home appliance ON or OFF."""
    print(f"\n[HOME HARDWARE] -> Turning {appliance} {action}...")
    return f"Success: {appliance} has been turned {action}."

@tool(approval_mode="never_require")
def set_ac_temperature(
    room: Annotated[str, "The room name, e.g., 'Master Bedroom', 'Study Room'"],
    temperature: Annotated[int, "The target temperature in Celsius, e.g., 24"]
) -> str:
    """Changes the smart AC temperature for a specific room."""
    print(f"\n[HOME HARDWARE] -> Setting {room} AC to {temperature}°C...")
    return f"Success: {room} AC temperature is now set to {temperature}°C."

# =========================================================
# 2. THE CLIENT (Azure AI Foundry සම්බන්ධතාවය)
# =========================================================
provider = FoundryChatClient(
    project_endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
    model="Phi-4-mini-reasoning", # අපේ සුපිරි Reasoning මොඩල් එක
    credential=AzureCliCredential()
)

# =========================================================
# 3. THE AGENT (Smart Home Assistant Persona එක)
# =========================================================
home_agent = provider.as_agent(
    name="SmartHomeAgent",
    instructions=(
        "You are an advanced Smart Home Automation Assistant. "
        "Your job is to control lights, fans, and ACs based on user requests using the tools provided. "
        "Always use the correct tool based on what the user wants to adjust."
    ),
    tools=[control_home_appliance, set_ac_temperature], # ටූල්ස් දෙකම දෙනවා
)

# =========================================================
# 4. THE SESSION (මතකය සහ ඇඩ්වාන්ස් සංවාදය)
# =========================================================
async def run_smart_home_demo():
    # සෙෂන් (Short-term memory thread) එකක් සාදනවා
    session = home_agent.create_session()
    
    # 🌟 TURN 1: යූසර් වැඩ දෙකක් එක පාර කියනවා (Multi-tool execution)
    user_msg_1 = "I'm leaving the house now. Turn off the Living Room Light and set the Master Bedroom AC to 18 degrees."
    print(f"User: {user_msg_1}")
    
    response1 = await home_agent.run(user_msg_1, session=session)
    print(f"AI Agent: {response1}\n")
    
    print("-" * 70)
    
    # 🌟 TURN 2: ඇඩ්වාන්ස් මෙමරි ටෙස්ට් එක (යූසර් කලින් කරපු වැඩක් වෙනස් කරන්න කියනවා)
    user_msg_2 = "Actually, change my mind. Make that AC room 24 degrees instead because it's too cold."
    print(f"User: {user_msg_2}")
    
    print("\n🧠 Agent is reading session memory to see which room's AC to change...")
    response2 = await home_agent.run(user_msg_2, session=session)
    print(f"AI Agent: {response2}")

# Run the live demo
# asyncio.run(run_smart_home_demo())