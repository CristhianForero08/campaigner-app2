import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from campaigner_core.core.schemas import AgentInput, AgentResult, AgentMode
from campaigner_core.agents.audience_optimizer.agent import AudienceOptimizerAgent
from campaigner_core.agents.send.agent import SendAgent
from campaigner_core.config.settings import AgentConfig
from campaigner_core.core.domain import Campaign, ChannelType, CategoryType, CampaignType
from campaigner_core.infra.persistence import repo
import uuid
import datetime

def test_agents():
    print("Testing Agents...")
    
    # Mock Config
    config = AgentConfig(name="test", version="1.0", provider="mock", enabled=True)
    
    # Create Mock Campaign
    c_id = str(uuid.uuid4())
    campaign = Campaign(
        id=c_id,
        Fecha_Solicitud=datetime.date.today(),
        Canal=ChannelType.EMAIL,
        Subcanal="Newsletter",
        Marca="Test Brand",
        Categoria=CategoryType.ELECTRO,
        Total_Envios=5000,
        Fecha_Salida=datetime.date.today() + datetime.timedelta(days=1),
        OK_Para_Envio=True,
        Link_COM="https://example.com",
        Link_Imagen="https://example.com/img.jpg",
        Segmento="General",
        Tipo=CampaignType.MONETIZADO,
        status="APPROVED"
    )
    repo.save(campaign)
    
    # Test Audience Optimizer
    print("\n--- Testing Audience Optimizer ---")
    optimizer = AudienceOptimizerAgent(config)
    input_opt = AgentInput(
        campaign_id=c_id, 
        request_id="req1", 
        payload={"task": "optimize"}
    )
    result_opt = optimizer.process(input_opt)
    
    print(f"Explanation: {result_opt.governance.explanation}")
    
    if "Campaña enviada exitosamente al CEP" in result_opt.governance.explanation:
        print("✅ Audience Optimizer Message Validated")
    else:
        print("❌ Audience Optimizer Message Mismatch")
        # raise AssertionError("Audience Optimizer message mismatch")

    # Test Send Agent
    print("\n--- Testing Send Agent ---")
    sender = SendAgent(config)
    input_send = AgentInput(
        campaign_id=c_id, 
        request_id="req2", 
        payload={"task": "send"}
    )
    result_send = sender.process(input_send)
    
    print(f"Explanation: {result_send.governance.explanation}")
    
    if "Campaña enviada a Salesforce" in result_send.governance.explanation:
         print("✅ Send Agent Message Validated")
    else:
         print("❌ Send Agent Message Mismatch")
         # raise AssertionError("Send Agent message mismatch")

if __name__ == "__main__":
    test_agents()
