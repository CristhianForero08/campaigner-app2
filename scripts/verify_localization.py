
import sys
import os
import asyncio
from datetime import date

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from campaigner_core.core.domain import Campaign, ChannelType, CategoryType, CampaignType
from campaigner_core.core.schemas import AgentInput, AgentMode
from campaigner_core.config.settings import AgentConfig
from campaigner_core.agents.copywriter.agent import CopywriterAgent
from campaigner_core.agents.brand_guardian.agent import BrandGuardianAgent

def verify_localization():
    print("--- Verifying Localization ---")

    # 1. Mock Campaign
    campaign = Campaign(
        id="test-loc-001",
        Fecha_Solicitud=date.today(),
        Canal=ChannelType.EMAIL,
        Subcanal="Newsletter",
        Marca="Falabella",
        Categoria=CategoryType.MODA,
        Total_Envios=5000,
        Fecha_Salida=date.today(),
        OK_Para_Envio=True,
        Link_COM="https://falabella.com",
        Segmento="Mujeres 25-35",
        status="CREADO",
        Tipo=CampaignType.MONETIZADO
    )

    # 2. Check Copywriter
    print("\n[Copywriter]")
    copy_agent = CopywriterAgent(AgentConfig(enabled=True, model="mock-v1", version="1.0.0", provider="mock"))
    input_data = AgentInput(request_id="req-1", campaign_id="test-loc-001", payload={}, mode=AgentMode.STANDARD)
    
    # We need to mock the repo.get since the agent calls it
    # Ideally we'd inject it, but for this script we can just MonkeyPatch or ensure the campaign is in the DB?
    # Actually, simpler: Since we're just checking the *logic*, let's instantiate the generator directly if possible,
    # OR save the campaign to the DB first. Ideally saving to DB is cleaner for the agent to find it.
    
    from campaigner_core.infra.persistence import repo
    repo.save(campaign)

    result_copy = copy_agent.process(input_data)
    
    if result_copy.success:
        content = result_copy.data["content"]
        print(f"Subject: {content['subject']}")
        print(f"Body: {content['body']}")
        print(f"CTA: {content['cta_primary']}")
        
        if "Hola" in content['body'] and "Comprar Ahora" in content['cta_primary']:
            print("✅ Copywriter localized successfully.")
        else:
            print("❌ Copywriter output seems to be in English.")
    else:
        print(f"❌ Copywriter failed: {result_copy.error}")

    # 3. Check Brand Guardian
    print("\n[Brand Guardian]")
    # Update mock campaign to have a forbidden word
    campaign.comment = "Esto es spam gratis"
    repo.save(campaign)
    
    bg_agent = BrandGuardianAgent(AgentConfig(enabled=True, model="mock-v1", version="1.0.0", provider="mock"))
    result_bg = bg_agent.process(input_data)
    
    # Expect failure due to forbidden word
    if not result_bg.success:
        issues = result_bg.data["issues"]
        print(f"Issues Found: {issues}")
        if any("Palabra prohibida" in issue for issue in issues):
             print("✅ Brand Guardian localized successfully (Issues detected in Spanish).")
        else:
             print("❌ Brand Guardian issues seem to be in English.")
    else:
        print("❌ Brand Guardian unexpected success (should fail on 'spam').")

if __name__ == "__main__":
    verify_localization()
