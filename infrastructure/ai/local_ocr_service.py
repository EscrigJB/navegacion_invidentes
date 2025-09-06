"""
Servicio de OCR local para reconocimiento de texto sin nube.
"""
from typing import Dict, Any

class LocalOCRService:
    """
    Reconoce texto en imágenes usando modelos locales.
    
    Ventajas:
        - Sin latencia de red
        - Privacidad
        - Funciona offline
    """
    def __init__(self, model_path: str = "models/ocr.tflite"):
        self.model_path = model_path
        self.is_loaded = False
        self.load_model()

    def load_model(self) -> None:
        """Carga el modelo de OCR (simulado)."""
        print(f"🧠 Cargando modelo OCR desde {self.model_path}")
        self.is_loaded = True

    def recognize_text(self, image) -> str:
        """
        Reconoce texto en una imagen.
        
        Args:
            image: Imagen en formato PIL, numpy, etc.
        
        Returns:
            str: Texto reconocido.
        """
        if not self.is_loaded:
            raise RuntimeError("Modelo OCR no cargado")
        
        # Simulación
        import random
        signs = ["Farmacia", "Salida", "Ascensor", "Consulta 3B", "Prohibido el paso"]
        return random.choice(signs)
