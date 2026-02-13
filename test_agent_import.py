#!/usr/bin/env python3
"""
Test importing campaign_creation agent directly to see the error
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

print("=== Direct Import Test ===\n")

# Test 1: Import the module
try:
    from campaigner_core.agents.campaign_creation import agent as creation_module
    print("✓ Module imported successfully")
    print(f"  Module: {creation_module}")
    print(f"  Module attributes: {dir(creation_module)}")
except Exception as e:
    print(f"✗ Module import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 2: Import the class
try:
    from campaigner_core.agents.campaign_creation.agent import CampaignCreationAgent
    print("\n✓ Class imported successfully")
    print(f"  Class: {CampaignCreationAgent}")
except Exception as e:
    print(f"\n✗ Class import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 3: Check if it's a subclass of AgentInterface
try:
    from campaigner_core.core.interfaces import AgentInterface
    print(f"\n✓ AgentInterface imported")
    print(f"  Is subclass: {issubclass(CampaignCreationAgent, AgentInterface)}")
except Exception as e:
    print(f"\n✗ Subclass check failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Try to instantiate it with a config
try:
    from campaigner_core.config.settings import settings
    from pydantic import BaseModel
    
    # Get the config for campaign_creation
    if 'campaign_creation' in settings.agents:
        config = settings.agents['campaign_creation']
        print(f"\n✓ Config found: {config}")
        
        # Try to create an instance
        instance = CampaignCreationAgent(config)
        print(f"✓ Instance created successfully: {instance}")
        print(f"  Name: {instance.get_name()}")
        print(f"  Version: {instance.get_version()}")
    else:
        print(f"\n✗ 'campaign_creation' not in settings.agents")
        print(f"  Available: {list(settings.agents.keys())}")
        
except Exception as e:
    print(f"\n✗ Instantiation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n=== All tests passed! ===")
