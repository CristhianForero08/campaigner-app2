from fastapi.testclient import TestClient
from main import app
from campaigner_core.infra.persistence import repo
import os

# Cleanup DB for clean test
if os.path.exists("campaigner.db"):
    try:
        os.remove("campaigner.db")
    except:
        pass

# Re-init DB schema since we deleted the file
repo._init_db()


def test_e2e_flow():
    print("--- Starting MVP End-to-End Verification ---")

    with TestClient(app) as client:
        # 1. Create Campaign
        payload = {
            "Fecha_Solicitud": "2023-11-01",
            "Canal": "Email",
            "Subcanal": "Black Friday Pre-Sale",
            "Marca": "Samsung",
            "Categoria": "Electro",
            "Tipo": "Monetizado",
            "Segmento": "Tech Enthusiasts",
            "Fecha_Legal": "2023-11-30",
            "Comentario": "Campaign for Black Friday",
            "Total_Envios": 50000,
            "Fecha_Salida": "2023-11-10",
            "OK_Para_Envio": True,
            "Link_COM": "https://samsung.com/offers",
            "Link_Imagen": "https://imgs.samsung.com/hero.jpg"
        }
        
        print("\n[1] Creating Campaign via API...")
        response = client.post("/api/v1/campaigns", json=payload)
        assert response.status_code == 200, f"Failed: {response.text}"
        campaign = response.json()
        campaign_id = campaign["id"]
        print(f"    [OK] Created Campaign ID: {campaign_id}")

        # 2. Verify DB Persistence
        print("\n[2] Verifying Persistence...")
        stored = repo.get(campaign_id)
        assert stored is not None
        assert stored.brand == "Samsung"
        assert str(stored.legal_date) == "2023-11-30"
        assert stored.type.value == "Monetizado"
        assert stored.comment == "Campaign for Black Friday"
        print("    [OK] Campaign saved to SQLite")

        # 3. Run Copywriter Agent
        print("\n[3] Triggering Copywriter Agent...")
        exec_payload = {
            "campaign_id": campaign_id,
            "mode": "STANDARD",
            "payload": {}
        }
        response = client.post("/api/v1/agents/copywriter/execute", json=exec_payload)
        assert response.status_code == 200, f"Failed: {response.text}"
        result = response.json()
        print("    [OK] Agent executed successfully")
        print(f"    Confidence Score: {result['governance']['confidence_score']}")
        
        # 4. Verify Output Persistence
        print("\n[4] Verifying Output Persistence...")
        # Refetch campaign
        response = client.get(f"/api/v1/campaigns/{campaign_id}")
        updated_campaign = response.json()
        
        outputs = updated_campaign["agent_outputs"]
        assert "copywriter" in outputs
        assert outputs["copywriter"]["success"] is True
        outputs = updated_campaign["agent_outputs"]
        assert "copywriter" in outputs
        assert outputs["copywriter"]["success"] is True
        print("    [OK] Output found in Campaign record")
        
        content = outputs['copywriter']['data']['content']
        # Email should have rich content
        if stored.type.value == "Monetizado": 
             assert "subject" in content
             assert "html_preview" in content
             print(f"    Generated Subject: {content['subject']}")

        # 4. Run Other Agents
        agents = ["brand_guardian", "legal_compliance", "designer", "campaign_qa", "crm_engineer", "audience_optimizer"]
        for agent_name in agents:
            print(f"\n[4.{agents.index(agent_name)+1}] Executing {agent_name.upper()}...")
            exec_payload_generic = {
                "campaign_id": campaign_id,
                "payload": {},
                "mode": "STANDARD",
                "context": {}
            }
            resp_agent = client.post(f"/api/v1/agents/{agent_name}/execute", json=exec_payload_generic)
            
            print(f"    [POST] {agent_name} -> {resp_agent.status_code}")
            if resp_agent.status_code != 200:
                print(f"    ERROR RESPONSE: {resp_agent.text}")
                with open("response_error.txt", "w", encoding="utf-8") as f:
                    f.write(resp_agent.text)
            
            assert resp_agent.status_code == 200
            res_json = resp_agent.json()
            assert res_json["success"] is True
            print(f"    [OK] {agent_name} executed successfully")

            # Specific checks
            if agent_name == "designer":
                colors = res_json['data']['design_specs']['palette']
                print(f"    Palette: {colors}")
            
            if agent_name == "campaign_qa":
                final_status = res_json['success']
                checklist = res_json['data']['checklist']
                print(f"    Final QA Status: {'READY' if final_status else 'NOT READY'}")
                print(f"    Checklist: {checklist}")
            
            if agent_name == "audience_optimizer":
                opt = res_json['data']['optimization']
                print(f"    Optimization: {opt['original_audience']} -> {opt['optimized_audience']}")

        # 5. Final Approval
        print("\n[5] Approving Campaign...")
        stored.status = "APPROVED"
        # We need to send as dict
        update_payload = stored.model_dump()
        update_payload['status'] = 'APPROVED'
        # Fix date serialization often easier by re-reading or simple dict
        # Actually simplest is just to PUT the modifyable fields or the whole object from previous GET
        
        # Re-get fresh to ensure we have all fields
        fresh = client.get(f"/api/v1/campaigns/{campaign_id}").json()
        fresh['status'] = 'APPROVED'
        
        resp_approve = client.put(f"/api/v1/campaigns/{campaign_id}", json=fresh)
        assert resp_approve.status_code == 200
        print("    [OK] Campaign status set to APPROVED")

        print("\n--- Verification Complete - System is GO ---")

if __name__ == "__main__":
    test_e2e_flow()
