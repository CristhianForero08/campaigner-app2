from typing import Any, Dict
from campaigner_core.core.interfaces import AgentInterface
from campaigner_core.core.schemas import AgentInput, AgentResult, AgentMode
from campaigner_core.core.logging import get_logger

logger = get_logger("AGENT.CREATION")

class CampaignCreationAgent(AgentInterface):
    """
    Generates the final HTML/Assets for the campaign.
    Input: Copy, Design (Image), Legal constraints.
    Output: HTML code, Asset URLs.
    """
    
    def __init__(self, config):
        self.config = config
        self.name = "campaign_creation"
    
    def health_check(self) -> bool:
        return True
    
    def process(self, input_data: AgentInput) -> AgentResult:
        logger.info(f"Processing Campaign Creation for {input_data.campaign_id}")
        
        # In a real agent, this would combine copy + image + template.
        # Here we mock the HTML generation.
        
        campaign_context = input_data.context or {}
        copy_data = campaign_context.get("copywriter", {}).get("data", {})
        design_data = campaign_context.get("designer", {}).get("data", {})
        
        subject_line = copy_data.get("subject_line", "¡Oferta Especial!")
        main_headline = copy_data.get("headline", "Descubre lo nuevo")
        body_text = copy_data.get("body", "Tenemos grandes descuentos para ti.")
        image_url = design_data.get("image_url", "https://via.placeholder.com/600x300")
        
        mock_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>{subject_line}</title>
            <style>
                body {{ font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px; }}
                .container {{ max-width: 600px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; }}
                .hero {{ width: 100%; height: auto; border-radius: 4px; }}
                h1 {{ color: #333; }}
                p {{ color: #666; line-height: 1.6; }}
                .cta-button {{ display: inline-block; background-color: #ACD900; color: #000; padding: 10px 20px; text-decoration: none; border-radius: 4px; font-weight: bold; margin-top: 20px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <img src="{image_url}" alt="Hero Image" class="hero"/>
                <h1>{main_headline}</h1>
                <p>{body_text}</p>
                <a href="#" class="cta-button">Ver Ofertas</a>
                <p style="font-size: 12px; color: #999; margin-top: 30px;">
                    Términos y condiciones aplican.
                </p>
            </div>
        </body>
        </html>
        """
        
        return AgentResult(
            agent_name=self.get_name(),
            success=True,
            data={
                "html_content": mock_html,
                "preview_url": "/api/v1/preview/" + input_data.campaign_id, # Mock endpoint
                "assets": [
                    {"type": "image", "url": image_url},
                    {"type": "html", "size": f"{len(mock_html)} bytes"}
                ],
                "explanation": "HTML generado combinando copy, diseño y legales."
            }
        )

    def get_name(self) -> str:
        return "campaign_creation"

    def get_version(self) -> str:
        return self.config.version
