"""
Gateway para Google Cloud Vision API.
"""
from typing import Dict, Any

class GoogleVisionGateway:
    """
    Analiza imágenes con IA para:
        - OCR (leer textos)
        - Reconocer objetos
        - Describir escenas
    """
    def __init__(self, api_key: str):
        self.api_key = api_key

    def analyze_image(self, image) -> Dict[str, Any]:
        # Simulación
        return {
            "description": "Persona frente a usted",
            "text": "Farmacia",
            "objects": ["persona", "silla", "puerta"]
        }
