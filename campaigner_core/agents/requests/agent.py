from campaigner_core.core.schemas import AgentInput, AgentResult, GovernanceBlock, AgentMetadata
from campaigner_core.config.settings import AgentConfig
from campaigner_core.agents.generic_mock import GenericMockAgent
import time

class RequestsAgent(GenericMockAgent):
    def __init__(self, config: AgentConfig):
        super().__init__(config, agent_name="requests")

    def process(self, input_data: AgentInput) -> AgentResult:
        start_time = time.time()
        
        # Mock Requests Data
        # In a real app, this might query a 'Requests' table or Jira integration
        pending_requests = [
             {"id": "REQ-001", "title": "Preparación Black Friday", "requester": "Equipo Marketing", "priority": "Alta", "status": "Pendiente"},
             {"id": "REQ-002", "title": "Revisión Newsletter Q3", "requester": "Equipo Contenido", "priority": "Media", "status": "En Progreso"},
             {"id": "REQ-003", "title": "Assets Lanzamiento Producto", "requester": "Producto", "priority": "Urgente", "status": "Pendiente"}
        ]

        return AgentResult(
            request_id=input_data.request_id,
            success=True,
            data={
                "pending_count": 3,
                "requests": pending_requests,
                "action_items": [
                     "Aprobar brief 'Preparación Black Friday'",
                     "Revisar assets para 'Newsletter Q3'"
                 ]
            },
            governance=GovernanceBlock(
                confidence_score=1.0,
                explanation="Solicitudes recuperadas del sistema de tickets.",
                policy_checks=[],
                fallback_triggered=False
            ),
            metadata=AgentMetadata(
                agent_name="requests",
                agent_version="1.0.0",
                execution_time_ms=(time.time() - start_time) * 1000
            )
        )
