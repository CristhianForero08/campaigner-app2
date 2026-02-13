import sys
import os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from campaigner_core.orchestrator.registry import registry
from campaigner_core.config.settings import settings

print("=== Agent Registry Diagnostic ===\n")
print(f"Total agents in config: {len(settings.agents)}")
print(f"Enabled agents in config:")
for name, config in settings.agents.items():
    print(f"  - {name}: enabled={config.enabled}, provider={config.provider}")

print(f"\n=== Registered Agents in Registry ===")
print(f"Total registered: {len(registry.list_agents())}")
for agent_name in registry.list_agents():
    try:
        agent = registry.get_agent(agent_name)
        print(f"  ✓ {agent_name} (v{agent.get_version()})")
    except Exception as e:
        print(f"  ✗ {agent_name}: {e}")

print(f"\n=== Testing campaign_creation Specifically ===")
try:
    agent = registry.get_agent("campaign_creation")
    print(f"✓ campaign_creation found: {agent}")
    print(f"  Name: {agent.get_name()}")
    print(f"  Version: {agent.get_version()}")
except Exception as e:
    print(f"✗ campaign_creation NOT found")
    print(f"  Error: {e}")

# Try to manually load it
print(f"\n=== Attempting Manual Import ===")
try:
    from campaigner_core.agents.campaign_creation.agent import CampaignCreationAgent
    print(f"✓ CampaignCreationAgent class imported successfully")
    print(f"  Class: {CampaignCreationAgent}")
except Exception as e:
    print(f"✗ Import failed: {e}")
    import traceback
    traceback.print_exc()
