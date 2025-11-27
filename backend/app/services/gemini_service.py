import google.generativeai as genai
from app.core.config import settings
import json


class GeminiService:
    def __init__(self):
        if settings.GEMINI_API_KEY:
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.model = genai.GenerativeModel('gemini-pro')
        else:
            self.model = None
    
    async def process_crime_report(self, texto: str) -> dict:
        """
        Procesa el texto de una denuncia usando Gemini y extrae información estructurada.
        """
        if not self.model:
            return {
                "tipo": "No clasificado",
                "modalidad": "No clasificado",
                "ubicacion": {"direccion": "", "latitud": None, "longitud": None},
                "involucrados": "",
                "confianza": 0.0
            }
        
        prompt = f"""
Eres un analista de inteligencia criminal de la Provincia de Tucumán, Argentina.
Analiza el siguiente relato de denuncia y extrae la información estructurada en formato JSON.

TIPOS DE DELITOS (según Código Procesal Penal de Tucumán):
- Robo Agravado
- Robo Simple
- Hurto
- Hurto Agravado
- Homicidio
- Lesiones
- Amenazas
- Estafa

MODALIDADES DELICTIVAS (específicas de Tucumán):
- Motochorro (robo en moto)
- Mechera (hurto en comercios)
- Escruche (robo a transeúntes)
- Piraña (robo en grupo)
- Rompe Vidrios (robo en vehículos)
- Punga (hurto de carteras/celulares)
- Cuento del Tío (estafa)
- Arrebato (robo sin violencia)

TEXTO DE LA DENUNCIA:
{texto}

Responde ÚNICAMENTE con un JSON válido con esta estructura:
{{
    "tipo": "tipo de delito",
    "modalidad": "modalidad específica",
    "ubicacion": {{
        "direccion": "dirección extraída del texto",
        "latitud": null,
        "longitud": null
    }},
    "involucrados": "descripción de sospechosos",
    "confianza": 0.85
}}
"""
        
        try:
            response = self.model.generate_content(prompt)
            # Extraer JSON de la respuesta
            text = response.text.strip()
            # Remover markdown si existe
            if text.startswith("```json"):
                text = text[7:]
            if text.endswith("```"):
                text = text[:-3]
            
            result = json.loads(text.strip())
            return result
        except Exception as e:
            print(f"Error procesando con Gemini: {e}")
            return {
                "tipo": "Error en procesamiento",
                "modalidad": "Error en procesamiento",
                "ubicacion": {"direccion": "", "latitud": None, "longitud": None},
                "involucrados": "",
                "confianza": 0.0
            }


gemini_service = GeminiService()
