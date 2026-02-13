import requests
import json

print("=== Testing Campaign Creation Agent API ===\n")

# Test 1: Check if server is running
try:
    response = requests.get("http://localhost:8000/health", timeout=5)
    print(f"✓ Server is running")
    print(f"  Health check: {response.json()}")
except Exception as e:
    print(f"✗ Server is NOT running: {e}")
    exit(1)

# Test 2: List all agents
try:
    response = requests.get("http://localhost:8000/api/v1/agents", timeout=5)
    agents = response.json()
    print(f"\n✓ Agents endpoint accessible")
    print(f"  Total agents: {len(agents)}")
    
    agent_names = [a['name'] for a in agents]
    print(f"  Available: {agent_names}")
    
    if 'campaign_creation' in agent_names:
        print(f"  ✓ campaign_creation is registered!")
    else:
        print(f"  ✗ campaign_creation is NOT registered")
        print(f"  Missing from: {agent_names}")
except Exception as e:
    print(f"\n✗ Failed to list agents: {e}")

# Test 3: Get a campaign to test with
try:
    response = requests.get("http://localhost:8000/api/v1/campaigns", timeout=5)
    campaigns = response.json()
    
    if campaigns:
        test_campaign = campaigns[0]
        campaign_id = test_campaign['id']
        print(f"\n✓ Found test campaign: {campaign_id}")
        
        # Test 4: Execute campaign_creation agent
        payload = {
            "campaign_id": campaign_id,
            "mode": "STANDARD",
            "context": test_campaign.get('agent_outputs', {})
        }
        
        print(f"\nTesting campaign_creation execution...")
        response = requests.post(
            "http://localhost:8000/api/v1/agents/campaign_creation/execute",
            json=payload,
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Response: {json.dumps(result, indent=2)}")
        
        if response.status_code == 200 and result.get('success'):
            print(f"\n✅ SUCCESS! Agent executed successfully")
        else:
            print(f"\n❌ FAILED: {result.get('error', 'Unknown error')}")
            
except Exception as e:
    print(f"\n✗ Failed to test agent execution: {e}")
    import traceback
    traceback.print_exc()
