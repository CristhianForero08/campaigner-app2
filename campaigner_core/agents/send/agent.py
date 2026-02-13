from campaigner_core.core.domain import Campaign
from campaigner_core.core.schemas import AgentInput, AgentResult, GovernanceBlock, AgentMetadata
from campaigner_core.config.settings import AgentConfig
from campaigner_core.agents.generic_mock import GenericMockAgent
from campaigner_core.infra.persistence import repo
import time

class SendAgent(GenericMockAgent):
    def __init__(self, config: AgentConfig):
        super().__init__(config, agent_name="send")

    def process(self, input_data: AgentInput) -> AgentResult:
        start_time = time.time()
        campaign = repo.get(input_data.campaign_id)
        
        if not campaign:
            return AgentResult(success=False, error="Campaign not found", request_id=input_data.request_id)
        
        # Simulate API call to Salesforce / ESP
        time.sleep(0.5) 
        
        # In a real scenario, we would update campaign.status here or via an event
        # For this mock, we'll just return the success data
        
        return AgentResult(
            request_id=input_data.request_id,
            success=True,
            data={
                "status": "SENT",
                "platform": "Salesforce Marketing Cloud",
                "message_id": f"sfc_{input_data.campaign_id[:8]}",
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "recipients": campaign.agent_outputs.get("audience_optimizer", {}).get("data", {}).get("optimization", {}).get("optimized_audience", 0)
            },
            governance=GovernanceBlock(
                confidence_score=1.0,
                explanation="Campaña enviada a Salesforce Marketing Cloud.",
                policy_checks=["API Connection", "Auth Valid"],
                fallback_triggered=False
            ),
            metadata=AgentMetadata(
                agent_name="send",
                agent_version="1.0.0",
                execution_time_ms=(time.time() - start_time) * 1000
            )
        )
