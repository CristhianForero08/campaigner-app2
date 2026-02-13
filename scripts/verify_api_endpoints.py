import requests
import json
import time

BASE_URL = "http://localhost:8000/api/v1"

def print_pass(msg):
    print(f"✅ PASS: {msg}")

def print_fail(msg):
    print(f"❌ FAIL: {msg}")

def verify_reports_agent():
    print("\n--- Verifying Reports (Analytics) Agent ---")
    try:
        url = f"{BASE_URL}/agents/analytics/execute"
        payload = {
            "campaign_id": "global-reports",
            "mode": "STANDARD"
        }
        resp = requests.post(url, json=payload)
        
        if resp.status_code == 200:
            data = resp.json()
            if data.get("success") and "kpis" in data.get("data", {}):
                print_pass("Analytics Agent returned success and KPIs")
                print(f"   KPIs: {data['data']['kpis']}")
            else:
                print_fail(f"Analytics Agent unexpected response: {data}")
        else:
            print_fail(f"Analytics Agent HTTP {resp.status_code}: {resp.text}")
            
    except Exception as e:
        print_fail(f"Exception calling Analytics Agent: {e}")

def verify_requests_agent():
    print("\n--- Verifying Requests Agent ---")
    try:
        url = f"{BASE_URL}/agents/requests/execute"
        payload = {
            "campaign_id": "global-requests",
            "mode": "STANDARD"
        }
        resp = requests.post(url, json=payload)
        
        if resp.status_code == 200:
            data = resp.json()
            if data.get("success") and "requests" in data.get("data", {}):
                print_pass("Requests Agent returned success and requests list")
                print(f"   Pending Requests: {len(data['data']['requests'])}")
            else:
                print_fail(f"Requests Agent unexpected response: {data}")
        else:
            print_fail(f"Requests Agent HTTP {resp.status_code}: {resp.text}")

    except Exception as e:
        print_fail(f"Exception calling Requests Agent: {e}")

if __name__ == "__main__":
    # Ensure server is running before running this
    print("Verifying API Endpoints...")
    verify_reports_agent()
    verify_requests_agent()
