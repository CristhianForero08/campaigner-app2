import sys
import os

# Ensure the project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from campaigner_core.core.domain import Campaign, CategoryType, ChannelType, CampaignType
from campaigner_core.infra.persistence import repo
from campaigner_core.orchestrator.registry import registry
from campaigner_core.core.schemas import AgentInput, AgentMode

# 1. Setup Mock Campaign
campaign = Campaign(
    id="test-campaign-001",
    brand="TechNova",
    category=CategoryType.ELECTRO,
    channel=ChannelType.EMAIL,
    type=CampaignType.MONETIZADO, # Fixed Enum
    subchannel="Newsletter",
    segment="Early Adopters",
    comment="Launch of new AI Phone. Urgent.",
    launch_date="2024-06-01",
    request_date="2024-05-20",       # Added
    total_sends=50000,               # Added
    ok_to_send=True,                 # Added
    link_commercial="https://technova.com/new-phone" # Added
)
repo.save(campaign)
print(f"Created Campaign: {campaign.id}")

# 2. Define Flow
flow = [
    "designer", 
    "copywriter", 
    "brand_guardian", 
    "campaign_qa", 
    "campaign_creation",
    "crm_engineer", 
    "audience_optimizer", 
    "send"
]

# 3. Execute Flow
print("\n--- Starting Agent Flow ---\n")

for agent_name in flow:
    print(f"Executing: {agent_name}...")
    try:
        agent = registry.get_agent(agent_name)
    except KeyError:
        # Try to load if not loaded (since we added 'send' to yaml but registry might not have auto-loaded it in this script context if settings not initialized properly)
        # However, registry.load_agents_from_config() should be called. 
        # For this script we rely on __init__ or manual load. 
        # We need to manually initialize settings and load agents
        from campaigner_core.config.settings import settings
        if not settings:
             # Force load? Or assume environment is set
             pass 
        registry.load_agents_from_config()
        try:
            agent = registry.get_agent(agent_name)
        except KeyError:
             print(f"ERROR: Agent {agent_name} not found!")
             continue

    # Prepare Input
    input_data = AgentInput(
        request_id=f"req-{agent_name}-001",
        campaign_id=campaign.id,
        payload={},
        mode=AgentMode.STANDARD,
        context=campaign.agent_outputs or {}
    )

    # Execute
    try:
        result = agent.process(input_data)
    except Exception as e:
        print(f"❌ {agent_name}: ERROR - {e}")
        break
    
    if result.success:
        print(f"✅ {agent_name}: SUCCESS")
        # Update Campaign
        # Re-fetch to get latest state if agent modified it (not likely for mock)
        campaign = repo.get(campaign.id) 
        if not campaign.agent_outputs:
             campaign.agent_outputs = {}
        campaign.agent_outputs[agent_name] = result.model_dump(mode='json')
        repo.save(campaign)
        
        # Print key output
        if agent_name == "designer":
            print(f"   -> Image: {result.data.get('image_url')}")
        elif agent_name == "copywriter":
            print(f"   -> Subject: {result.data.get('content', {}).get('subject')}")
        elif agent_name == "brand_guardian":
            print(f"   -> Legal Check: {result.data.get('validation', {}).get('legal_check')}")
        elif agent_name == "campaign_qa":
            print(f"   -> Prediction: {result.data.get('prediction')}")
        elif agent_name == "crm_engineer":
            print(f"   -> Approved: {result.data.get('approved')}")
        elif agent_name == "campaign_creation":
            print(f"   -> HTML Generated: {len(result.data.get('html_content', ''))} bytes")
        elif agent_name == "audience_optimizer":
            print(f"   -> Optimized Audience: {result.data.get('optimization', {}).get('optimized_audience')}")
        elif agent_name == "send":
            print(f"   -> Status: {result.data.get('status')}")

    else:
        print(f"❌ {agent_name}: FAILED - {result.error}")
        if result.governance:
             print(f"   Reason: {result.governance.explanation}")
        break

print("\n--- Flow Complete ---")
