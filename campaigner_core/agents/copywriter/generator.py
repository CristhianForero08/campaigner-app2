from typing import Dict, Any
from campaigner_core.core.domain import Campaign, ChannelType, CategoryType
from campaigner_core.agents.copywriter.templates import TemplateManager

class ContentGenerator:
    """
    The 'Brain' of the copywriter. 
    Selects templates and generates content (Simulated AI) based on context.
    """
    
    def __init__(self):
        self.template_manager = TemplateManager()
        
    def generate(self, campaign: Campaign) -> Dict[str, Any]:
        # 1. Select Template
        template = self.template_manager.get_template(campaign.channel)
        structure = template["structure"]
        
        # 2. Determine Tone
        tone = self._determine_tone(campaign)
        
        # 3. Generate Logic (Mocking LLM)
        # Context extraction
        ctx = {
            "brand": campaign.brand,
            "category": campaign.category.value,
            "segment": campaign.segment,
            "type": campaign.type.value,
            "comment": campaign.comment or "",
            "subchannel": campaign.subchannel,
            "link": str(campaign.link_commercial)
        }
        
        content = {}
        
        if campaign.channel in [ChannelType.EMAIL, ChannelType.WHATSAPP]:
            content = self._generate_rich_message(campaign, tone, ctx)
        elif campaign.channel in [ChannelType.SMS, ChannelType.PUSH, ChannelType.APP]:
            content = self._generate_short_message(campaign, tone, ctx)
        else:
            # Trigger
            content = self._generate_rich_message(campaign, tone, ctx)

        return {
            "template_used": template["template_id"],
            "tone_applied": tone,
            "final_content": content
        }

    def _determine_tone(self, campaign: Campaign) -> str:
        base_tone = "Profesional"
        if campaign.category in [CategoryType.BELLEZA, CategoryType.MODA]:
            base_tone = "Inspirador & Elegante"
        elif campaign.category == CategoryType.ELECTRO:
            base_tone = "Tecnológico & Directo"
        elif campaign.category == CategoryType.DEPORTES:
            base_tone = "Energético & Motivador"
            
        if campaign.type.value == "Casa":
            base_tone += " (Interno/Informativo)"
        if "urgency" in (campaign.comment or "").lower() or "urgencia" in (campaign.comment or "").lower():
            base_tone += " + Urgente"
            
        return base_tone

    def _generate_rich_message(self, campaign: Campaign, tone: str, ctx: Dict) -> Dict:
        # Simulating LLM
        subject = f"[{ctx['type']}] {ctx['brand']}: Exclusivo para {ctx['segment']}"
        if ctx['type'] == "Casa":
            subject = f"Recordatorio Amistoso de {ctx['brand']}"

        body = (f"¡Hola {ctx['segment']}! Sabemos que te encanta {ctx['category']}. "
                f"Por eso {ctx['brand']} ha preparado este {ctx['subchannel']} especialmente para ti. "
                f"Contexto: {ctx['comment']}. Tono: {tone}.")
        
        html_preview = f"""
        <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; border: 1px solid #ddd; border-radius: 8px; overflow: hidden;">
            <div style="background-color: #f8f9fa; padding: 20px; text-align: center;">
                <h1 style="color: #333; margin: 0;">{ctx['brand']}</h1>
                <p style="color: #666; font-size: 14px;">{ctx['category']} | {ctx['type']}</p>
            </div>
            <div style="padding: 20px;">
                <h2 style="color: #444;">{subject}</h2>
                <p style="line-height: 1.6; color: #555;">{body}</p>
                <div style="text-align: center; margin-top: 30px;">
                    <a href="{ctx['link']}" style="background-color: #ACD900; color: #1a1a1a; padding: 12px 24px; text-decoration: none; border-radius: 4px; font-weight: bold;">Comprar Ahora</a>
                </div>
            </div>
            <div style="background-color: #eee; padding: 15px; text-align: center; font-size: 12px; color: #888;">
                <p>Enviado a {ctx['segment']} • <a href="#">Desuscribirse</a></p>
            </div>
        </div>
        """

        return {
            "subject": subject,
            "preheader": f"Abre para ver ofertas de {ctx['category']} para {ctx['segment']}",
            "title": f"Lo Mejor de {ctx['brand']}",
            "body": body,
            "cta_primary": "Comprar Ahora",
            "html_preview": html_preview  # For visualization/download
        }

    def _generate_short_message(self, campaign: Campaign, tone: str, ctx: Dict) -> Dict:
        prefix = f"[{ctx['type']}] " if ctx['type'] == "Casa" else ""
        return {
            "body": f"{prefix}{ctx['brand']}: ¡Hola {ctx['segment']}! No te pierdas nuestras ofertas de {ctx['category']}. {ctx['comment']} {ctx['link']}"
        }
