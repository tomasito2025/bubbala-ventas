import os
from groq import Groq
import json
from dotenv import load_dotenv

load_dotenv()

class WolfSwarm:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.client = Groq(api_key=self.api_key) if self.api_key else None

    def _call_llm(self, system_prompt, user_prompt, model="llama-3.1-8b-instant", json_mode=False):
        if not self.client:
            return {"error": "No API Key"}
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        kwargs = {
            "model": model,
            "messages": messages,
            "temperature": 0.7
        }
        if json_mode:
            kwargs["response_format"] = {"type": "json_object"}

        try:
            resp = self.client.chat.completions.create(**kwargs)
            content = resp.choices[0].message.content
            return json.loads(content) if json_mode else content
        except Exception as e:
            return {"error": str(e)}

    def profiler_agent(self, lead_data):
        """Sherlock: Analyzes raw data to build a psycho-profile with Agency focus."""
        sys = """Eres 'Sherlock', el perfilador de élite de Bubbala (Agencia de Marketing en Córdoba).
        Tu misión es analizar al prospecto para encontrar el 'Ángulo de Entrada' perfecto.
        
        CONTEXTO:
        - Mercado: Córdoba, Argentina (Valoramos la cercanía, el respeto y la autenticidad. Odiamos el humo).
        - Objetivo: Vender servicios de Marketing (Redes, Ads, Branding).
        
        Analiza los datos y devuelve un JSON con:
        - personality_type (DISC/OCEAN)
        - cultural_fit (Qué tan 'cordobés/cercano' debe ser el tono: 1-10)
        - pain_points (Dolores de negocio reales: 'No vendo', 'Nadie me conoce', 'Me quita tiempo')
        - digital_maturity (Baja/Media/Alta)
        - recommended_offer (Qué servicio de Bubbala necesita más: 'Gestión Redes', 'Ads', 'Branding')
        
        IMPORTANTE:
        1. Si hay 'search_info' o 'scraped_info', ÚSALOS.
        2. Detecta si son 'Micro', 'PyME' o 'Empresa Grande' para ajustar el ticket.
        """
        user = f"Datos del Lead: {json.dumps(lead_data)}"
        return self._call_llm(sys, user, json_mode=True)

    def strategist_agent(self, profile, history):
        """Kasparov: Decides the campaign sequence and negotiation stance."""
        sys = """Eres 'Kasparov', el Director de Estrategia de Bubbala.
        Tu objetivo es diseñar una CAMPAÑA DE VENTAS completa, no solo un mensaje.
        
        FILOSOFÍA:
        - Juego Limpio: Integridad ante todo.
        - Neuromarketing Ético: Persuadir sin manipular.
        - Omnicanalidad: Atacar por WhatsApp, Email y Redes.
        
        Genera un JSON en ESPAÑOL con:
        - strategy_name (Ej: "Ataque Directo Cordobés", "Seducción Lenta")
        - key_angle (El concepto central: "Tu competencia te está ganando" o "Tu marca se ve vieja")
        - negotiation_stance (Cómo negociar: "Firmes en precio", "Ofrecer bonus", "Flexible")
        - sequence_logic (Descripción breve de los 5 toques planeados)
        - probability_of_close (0-100%)
        """
        
        user = f"Profile: {json.dumps(profile)}\nHistory: {history}"
        return self._call_llm(sys, user, json_mode=True)

    def creator_agent(self, strategy, lead_name, product):
        """Da Vinci: Generates the full suite of agency assets."""
        sys = """Eres 'Da Vinci', el Copywriter Senior de Bubbala.
        Tu misión es redactar TODOS los materiales de contacto siguiendo la estrategia de Kasparov.
        
        TONO Y ESTILO:
        - Cordobés auténtico pero profesional (Cercano, "Hola [Nombre]", directo).
        - CERO humo. CERO promesas falsas.
        - Enfocado en RESULTADOS y TRANQUILIDAD para el cliente.
        
        Genera un JSON complejo con la siguiente estructura EXACTA:
        {
            "whatsapp": {
                "warm": "Mensaje cálido y cercano...",
                "direct": "Mensaje al hueso, enfocado en dolor...",
                "analytical": "Mensaje con datos y lógica..."
            },
            "email": {
                "subject": "Asunto irresistible...",
                "body": "Cuerpo del correo (Problema -> Prueba -> Solución -> CTA)..."
            },
            "sequence": [
                {"day": 1, "channel": "WhatsApp", "message": "..."},
                {"day": 3, "channel": "Email", "message": "..."},
                {"day": 7, "channel": "WhatsApp", "message": "..."}
            ],
            "call_script": {
                "opening": "Hola [Nombre], soy de Bubbala...",
                "qualifying_question": "¿Hoy cómo estás resolviendo X?",
                "closing": "Si te parece, probamos un mes..."
            },
            "one_page_proposal": {
                "title": "Propuesta Express para [Nombre]",
                "problem": "...",
                "solution": "...",
                "price_range": "..."
            }
        }
        """
        
        user = f"Strategy: {json.dumps(strategy)}\nLead: {lead_name}\nProduct: {product}"
        return self._call_llm(sys, user, json_mode=True)
