"""
Traductor de texto a braille.
"""
class BrailleTranslator:
    """
    Convierte texto plano a código braille Unicode.
    
    Soporta español básico.
    """
    # Mapeo simple (solo letras para ejemplo)
    _char_to_braille = {
        'a': '⠁', 'b': '⠃', 'c': '⠉', 'd': '⠙', 'e': '⠑',
        'f': '⠋', 'g': '⠛', 'h': '⠓', 'i': '⠊', 'j': '⠚',
        'k': '⠅', 'l': '⠇', 'm': '⠍', 'n': '⠝', 'o': '⠕',
        'p': '⠏', 'q': '⠟', 'r': '⠗', 's': '⠎', 't': '⠞',
        'u': '⠥', 'v': '⠧', 'w': '⠺', 'x': '⠭', 'y': '⠽', 'z': '⠵'
    }

    def to_braille(self, text: str) -> str:
        """
        Convierte texto a braille.
        
        Args:
            text (str): Texto en español.
        
        Returns:
            str: Texto en braille Unicode.
        """
        result = ""
        for char in text.lower():
            if char.isalpha():
                result += self._char_to_braille.get(char, '?')
            elif char == ' ':
                result += ' '
        return result
