
"""
Script para arreglar todas las importaciones problemáticas del proyecto.
Ejecuta este script desde la carpeta navegacion_invidentes/
"""

import os
import re
import sys

def fix_imports_in_file(filepath, project_root):
    """Arregla las importaciones en un archivo específico."""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        
        original_content = content
        lines = content.split('\n')
        new_lines = []
        
        for line in lines:
            original_line = line
            
            # Arreglar importaciones relativas problemáticas
            # from ...events.xxx -> from events.xxx
            if 'from ...' in line and 'import' in line:
                line = re.sub(r'from \.\.\.([a-zA-Z_][a-zA-Z0-9_]*)', r'from \1', line)
            
            # from ..events.xxx -> from events.xxx  
            elif 'from ..' in line and 'import' in line and 'from ...' not in line:
                line = re.sub(r'from \.\.([a-zA-Z_][a-zA-Z0-9_]*)', r'from \1', line)
            
            # from .events.xxx -> from events.xxx
            elif 'from .' in line and 'import' in line and 'from ..' not in line:
                line = re.sub(r'from \.([a-zA-Z_][a-zA-Z0-9_]*)', r'from \1', line)
            
            new_lines.append(line)
        
        new_content = '\n'.join(new_lines)
        
        if new_content != original_content:
            with open(filepath, 'w', encoding='utf-8') as file:
                file.write(new_content)
            return True
        
        return False
        
    except Exception as e:
        print(f"❌ Error procesando {filepath}: {e}")
        return False

def find_missing_modules(project_root):
    """Identifica módulos faltantes que causan errores de importación."""
    missing_modules = []
    
    # Verificar que existan los archivos clave
    critical_files = [
        'ports/domain_event.py',
        'ports/event_publisher.py', 
        'events/domain_event.py',
        'domain/entity/user_profile.py',
        'domain/enums/feedback_style.py',
        'application/services/navigation_command_service.py'
    ]
    
    for file_path in critical_files:
        full_path = os.path.join(project_root, file_path)
        if not os.path.exists(full_path):
            missing_modules.append(file_path)
    
    return missing_modules

def create_missing_files(project_root, missing_files):
    """Crea archivos básicos para módulos faltantes."""
    
    templates = {
        'ports/domain_event.py': '''"""
Definición base del evento de dominio.
"""

from abc import ABC
from datetime import datetime
from uuid import uuid4

class DomainEvent(ABC):
    """Clase base para eventos de dominio."""
    
    def __init__(self):
        self.event_id = str(uuid4())
        self.occurred_at = datetime.now()
        self.event_type = self.__class__.__name__
''',

        'events/domain_event.py': '''"""
Evento de dominio base.
"""

from ports.domain_event import DomainEvent

# Re-exportar para compatibilidad
__all__ = ['DomainEvent']
''',

        'ports/event_publisher.py': '''"""
Puerto para publicar eventos.
"""

from abc import ABC, abstractmethod
from ports.domain_event import DomainEvent

class EventPublisher(ABC):
    """Puerto para publicar eventos de dominio."""
    
    @abstractmethod
    def publish(self, event: DomainEvent) -> None:
        """Publica un evento de dominio."""
        pass
''',

        'domain/enums/feedback_style.py': '''"""
Estilos de retroalimentación disponibles.
"""

from enum import Enum

class FeedbackStyle(Enum):
    """Estilos de retroalimentación para el usuario."""
    DIRECT = "direct"
    POLITE = "polite"
    MINIMAL = "minimal"
    VERBOSE = "verbose"
''',

        'domain/enums/module_type.py': '''"""
Tipos de módulos del sistema.
"""

from enum import Enum

class ModuleType(Enum):
    """Tipos de módulos disponibles en el sistema."""
    GPS = "gps"
    AUDIO = "audio"
    HAPTIC = "haptic"
    BRAILLE = "braille"
    CAMERA = "camera"
    LIDAR = "lidar"
''',

        'domain/enums/power_mode.py': '''"""
Modos de energía del sistema.
"""

from enum import Enum

class PowerMode(Enum):
    """Modos de gestión de energía."""
    LOW_POWER = "low_power"
    NORMAL = "normal"
    HIGH_PERFORMANCE = "high_performance"
'''
    }
    
    created_files = []
    
    for file_path in missing_files:
        if file_path in templates:
            full_path = os.path.join(project_root, file_path)
            
            # Crear directorio si no existe
            directory = os.path.dirname(full_path)
            if not os.path.exists(directory):
                os.makedirs(directory)
                print(f"📁 Directorio creado: {directory}")
            
            # Crear archivo
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(templates[file_path])
            
            created_files.append(file_path)
            print(f"📄 Archivo creado: {file_path}")
    
    return created_files

def add_init_files(project_root):
    """Agrega archivos __init__.py faltantes para hacer los directorios paquetes Python."""
    directories = [
        'domain/enums',
        'domain/entity', 
        'application/services',
        'application/commands',
        'application/queries',
        'infrastructure/persistence',
        'infrastructure/diagnostic',
        'infrastructure/module',
        'adapters/input',
        'adapters/output', 
        'adapters/external'
    ]
    
    for directory in directories:
        full_dir = os.path.join(project_root, directory)
        init_file = os.path.join(full_dir, '__init__.py')
        
        if os.path.exists(full_dir) and not os.path.exists(init_file):
            with open(init_file, 'w', encoding='utf-8') as f:
                f.write('# Archivo __init__.py generado automáticamente\n')
            print(f"📄 __init__.py creado en {directory}")

def main():
    """Función principal para arreglar todas las importaciones."""
    project_root = os.getcwd()
    
    print("🔧 ARREGLANDO TODAS LAS IMPORTACIONES DEL PROYECTO")
    print("="*60)
    print(f"📁 Directorio del proyecto: {project_root}")
    
    # 1. Agregar archivos __init__.py
    print("\n📦 Agregando archivos __init__.py...")
    add_init_files(project_root)
    
    # 2. Identificar archivos faltantes
    print("\n🔍 Identificando módulos faltantes...")
    missing_files = find_missing_modules(project_root)
    
    if missing_files:
        print(f"❌ Módulos faltantes encontrados: {len(missing_files)}")
        for file in missing_files:
            print(f"   📄 {file}")
        
        print("\n🛠️ Creando archivos básicos...")
        created_files = create_missing_files(project_root, missing_files)
        print(f"✅ Creados {len(created_files)} archivos")
    else:
        print("✅ Todos los módulos críticos están presentes")
    
    # 3. Arreglar importaciones relativas
    print("\n🔄 Arreglando importaciones relativas...")
    files_modified = 0
    
    for root, dirs, files in os.walk(project_root):
        # Saltar directorios que no necesitamos
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != '__pycache__']
        
        for file in files:
            if file.endswith('.py') and file != os.path.basename(__file__):
                filepath = os.path.join(root, file)
                if fix_imports_in_file(filepath, project_root):
                    files_modified += 1
                    print(f"✅ Importaciones arregladas en: {os.path.relpath(filepath, project_root)}")
    
    print(f"\n🎉 PROCESO COMPLETADO")
    print(f"📊 Archivos con importaciones modificadas: {files_modified}")
    
    if created_files or files_modified > 0:
        print(f"\n💡 Ahora intenta ejecutar tu ejemplo_basico.py de nuevo")
    else:
        print(f"\n💡 No se necesitaron cambios. El problema puede ser otro.")

if __name__ == "__main__":
    main()