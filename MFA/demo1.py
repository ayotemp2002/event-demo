# --- MICROSOFT FOUNDRY AGENT SERVICE CLOUD DEMO ---
import os, asyncio
from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential

async def cloud_demo():
    project_client = AIProjectClient.from_connection_string(
        credential=AzureCliCredential(),
        conn_str=os.getenv("AZURE_AI_PROJECT_CONNECTION_STRING")
    )
    
    # 🌟 Azure Cloud එකේ Thread එකක් (Session) හදනවා. මේ ID එක කොහේ හරි සේව් කරගන්න පුළුවන්.
    thread = await project_client.agents.create_thread()
    print(f"☁️ Cloud Thread ID Created: {thread.id}")
    
    # DAY 1: යූසර් ඇවිත් නම සහ විස්තර කියනවා
    await project_client.agents.create_message(thread_id=thread.id, role="user", content="Hi, my name is Ayodhya and I am applying for the AI Engineer role.")
    
    # (කෝඩ් එක මෙතනින් නතර කරලා, පැයකින් ආයෙ රන් කරනවා කියා හිතන්න)
    # 🌟 සැබෑ මැජික් එක: අපි අලුත් සෙෂන් එකක් හදන්නේ නැහැ, පරණ thread.id එකමයි පාවිච්චි කරන්නේ!
    
    # DAY 2: යූසර් දවස් ගාණකට පස්සේ ඇවිත් නම නොකියා කෙලින්ම ඊළඟ ප්‍රශ්නය අහනවා
    await project_client.agents.create_message(thread_id=thread.id, role="user", content="Can you review if my role template is ready?")
    
    run = await project_client.agents.create_run(thread_id=thread.id, agent_id="your-cloud-agent-id")
    
    # Polling...
    while run.status in ["queued", "in_progress"]:
        await asyncio.sleep(1)
        run = await project_client.agents.get_run(thread_id=thread.id, run_id=run.id)
        
    messages = await project_client.agents.list_messages(thread_id=thread.id)
    print(f"AI Cloud Agent: {messages.data[0].content[0].text.value}") 
    # Output එකේ කියයි: "Yes Ayodhya, for the AI Engineer role..." කියලා ඌ නමයි රෝල් එකයි දෙකම ක්ලවුඩ් මෙමරියෙන් අරන්!

# asyncio.run(cloud_demo())