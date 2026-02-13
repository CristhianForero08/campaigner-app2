from campaigner_core.core.schemas import AgentInput, AgentResult, GovernanceBlock, AgentMetadata
from campaigner_core.config.settings import AgentConfig
from campaigner_core.agents.generic_mock import GenericMockAgent
import time
import random

class AnalyticsAgent(GenericMockAgent):
    def __init__(self, config: AgentConfig):
        super().__init__(config, agent_name="analytics")

    def process(self, input_data: AgentInput) -> AgentResult:
        start_time = time.time()
        
        # Mock Data Generation
        kpis = {
            "total_campaigns": 12,
            "active_campaigns": 3,
            "avg_open_rate": "24.5%",
            "avg_click_rate": "3.2%",
            "total_revenue": "$45.200.000",
            "growth": "+15% vs mes anterior"
        }
        
        recent_performance = [
            {"name": "Venta Verano", "channel": "Email", "open_rate": 28.0, "click_rate": 4.1, "revenue": 12000000},
            {"name": "Nueva Colección", "channel": "Instagram", "open_rate": 0.0, "click_rate": 1.5, "revenue": 5000000},
            {"name": "Oferta Flash", "channel": "SMS", "open_rate": 95.0, "click_rate": 8.0, "revenue": 8500000}
        ]

        return AgentResult(
            request_id=input_data.request_id,
            success=True,
            data={
                "kpis": kpis,
                "recent_performance": recent_performance,
                "insights": [
                    "Email está rindiendo un 20% mejor que social esta semana.",
                    "SMS tiene la tasa de conversión más alta para Ofertas Flash.",
                    "La tasa de rebote disminuyó un 0.5% tras la nueva segmentación."
                ]
            },
            governance=GovernanceBlock(
                confidence_score=1.0,
                explanation="Reporte generado exitosamente desde Data Warehouse.",
                policy_checks=[],
                fallback_triggered=False
            ),
            metadata=AgentMetadata(
                agent_name="analytics",
                agent_version="1.0.0",
                execution_time_ms=(time.time() - start_time) * 1000
            )
        )
