"""
Interfaz para módulos de diagnóstico.
"""
from abc import ABC, abstractmethod
from typing import Dict

class DiagnosticModule(ABC):
    """
    Contrato para cualquier módulo que pueda autodiagnosticarse.
    
    Usado por el SystemHealthMonitor.
    """
    @abstractmethod
    def run_self_test(self) -> Dict[str, any]:
        """
        Ejecuta una prueba interna.
        
        Returns:
            Dict[str, any]: Resultado con claves como "module", "healthy", "details".
        """
        pass
    
    @abstractmethod
    def get_module_type(self) -> str:
        """
        Devuelve el tipo de módulo.
        
        Returns:
            str: Tipo (ej: "basic", "braille", "health").
        """
        pass
