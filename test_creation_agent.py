import requests
import json

# Test the campaign_creation agent endpoint directly
url = "http://localhost:8000/api/v1/agents/campaign_creation/execute"

# First, get a campaign to test with
campaigns_res = requests.get("http://localhost:8000/api/v1/campaigns")
campaigns = campaigns_res.json()

if campaigns:
    test_campaign = campaigns[0]
    campaign_id = test_campaign['id']
    
    payload = {
        "campaign_id": campaign_id,
        "mode": "STANDARD",
        "context": test_campaign.get('agent_outputs', {})
    }
    
    print(f"Testing campaign_creation agent with campaign: {campaign_id}")
    print(f"Payload: {json.dumps(payload, indent=2)}")
    
    try:
        response = requests.post(url, json=payload)
        print(f"\nStatus Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
        print(f"Response text: {response.text}")
else:
    print("No campaigns found")
