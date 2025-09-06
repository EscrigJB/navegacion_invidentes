"""
Caché local para funcionamiento sin conexión.
"""
from typing import Dict, Any
import json
import os

class OfflineCache:
    """
    Almacena rutas, mapas y configuraciones en disco.
    
    Permite navegación offline en zonas sin GPS o red.
    """
    def __init__(self, cache_dir: str = "cache"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

    def save(self, key: str, data: Any) -> None:
        """
        Guarda datos en caché.
        
        Args:
            key (str): Clave única.
            data (Any): Datos a guardar.
        """
        path = os.path.join(self.cache_dir, f"{key}.json")
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self, key: str) -> Any:
        """
        Carga datos desde caché.
        
        Args:
            key (str): Clave del dato.
        
        Returns:
            Any: Datos cargados o None si no existen.
        """
        path = os.path.join(self.cache_dir, f"{key}.json")
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None

    def clear(self) -> None:
        """Limpia toda la caché."""
        import shutil
        shutil.rmtree(self.cache_dir)
        os.makedirs(self.cache_dir, exist_ok=True)
