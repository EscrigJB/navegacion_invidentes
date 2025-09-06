"""
Interfaz con hardware braille físico.
"""
class BrailleHardware:
    """
    Controlador para dispositivos braille dinámicos.
    
    Comunica con el hardware real (simulado aquí).
    """
    def __init__(self, device_id: str = "braille01"):
        self.device_id = device_id
        self.is_connected = True

    def display(self, braille_cells: str) -> None:
        """
        Muestra braille en el dispositivo.
        
        Args:
            braille_cells (str): Celdas braille en Unicode.
        """
        if self.is_connected:
            print(f"🖥️  Braille Hardware: {braille_cells}")
        else:
            print("❌ Braille: dispositivo no conectado")
