import requests
import time
import json
import datetime

BASE_URL = "http://localhost:8000/api/v1"

def print_step(msg):
    print(f"\n{'='*50}\n{msg}\n{'='*50}")

def verify_workflow():
    # 1. Create Campaign
    print_step("Creating Campaign")
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    
    payload = {
        "Fecha_Solicitud": str(today),
        "Fecha_Salida": str(tomorrow),
        "Marca": "TestBrand",
        "Categoria": "Electro",
        "Tipo": "Monetizado",
        "Fecha_Legal": str(tomorrow),
        "Segmento": "Test Segment",
        "Total_Envios": 50000,
        "Canal": "Email",
        "Subcanal": "Newsletter",
        "Link_COM": "https://example.com",
        "OK_Para_Envio": True
    }
    
    res = requests.post(f"{BASE_URL}/campaigns", json=payload)
    if res.status_code != 200:
        print(f"Failed to create campaign: {res.text}")
        return
    
    campaign = res.json()
    campaign_id = campaign["id"]
    print(f"Campaign Created: {campaign_id}")

    # 2. Run Agents Sequence
    agents = ["copywriter", "brand_guardian", "legal_compliance", "designer", "campaign_qa"]
    
    for agent in agents:
        print_step(f"Running Agent: {agent}")
        try:
            res = requests.post(f"{BASE_URL}/agents/{agent}/execute", json={"campaign_id": campaign_id}, timeout=30)
            if res.status_code != 200:
                print(f"Failed to run {agent}. Status: {res.status_code}\nBody: {res.text}")
                return
            result = res.json()
            print(f"Result for {agent}: {result.get('success')}")
            if result.get("success"):
                 print(f"Explanation: {result.get('governance', {}).get('explanation')}")
            
            if not result.get("success"):
                print(f"Error Details: {json.dumps(result, indent=2)}")
                return
        except Exception as e:
            print(f"Exception running {agent}: {e}")
            return

    # Check Campaign State before CRM Engineer
    print_step("Checking Campaign State")
    res = requests.get(f"{BASE_URL}/campaigns/{campaign_id}")
    campaign_data = res.json()
    outputs = campaign_data.get("agent_outputs", {})
    print(f"Agent Outputs Keys: {list(outputs.keys())}")
    
    # 3. Run CRM Engineer (Should Pass)
    print_step("Running CRM Engineer (Logic Check)")
    res = requests.post(f"{BASE_URL}/agents/crm_engineer/execute", json={"campaign_id": campaign_id})
    crm_result = res.json()
    print(json.dumps(crm_result, indent=2))
    
    if not crm_result.get("success"):
        print("CRM Engineer Failed unexpectedly!")
        # Don't return, let's see why
    else:
        print("CRM Engineer Passed!")

    # 4. Run Audience Optimizer (Should Pass with Warning)
    print_step("Running Audience Optimizer")
    res = requests.post(f"{BASE_URL}/agents/audience_optimizer/execute", json={"campaign_id": campaign_id})
    opt_result = res.json()
    print(json.dumps(opt_result, indent=2))

    # 5. Approve
    print_step("Approving Campaign")
    campaign["status"] = "APPROVED"
    res = requests.put(f"{BASE_URL}/campaigns/{campaign_id}", json=campaign)
    print(f"Approval Result: {res.status_code}")

# buffer output to file
import sys

class Logger(object):
    def __init__(self):
        self.terminal = sys.stdout
        self.log = open("verification_log.txt", "w", encoding="utf-8")

    def write(self, message):
        self.terminal.write(message)
        self.log.write(message)

    def flush(self):
        self.terminal.flush()
        self.log.flush()

sys.stdout = Logger()
sys.stderr = sys.stdout

if __name__ == "__main__":
    try:
        verify_workflow()
    except Exception as e:
        print(f"Verification Failed: {e}")
