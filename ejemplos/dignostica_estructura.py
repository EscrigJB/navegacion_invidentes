"""
Script de diagnóstico para identificar problemas de importación
Ejecuta este desde ejemplos/ejemplo_basico.py o guárdalo como diagnostico.py
"""

import sys
import os

def diagnosticar_estructura():
    """Diagnostica la estructura del proyecto y los paths."""
    
    print("🔍 DIAGNÓSTICO DEL SISTEMA DE IMPORTACIONES")
    print("=" * 50)
    
    # 1. Información básica
    print(f"📁 Archivo actual: {__file__}")
    print(f"📁 Directorio actual: {os.getcwd()}")
    
    # 2. Rutas calculadas
    current_file = os.path.abspath(__file__)
    current_dir = os.path.dirname(current_file)
    parent_dir = os.path.dirname(current_dir)
    
    print(f"📁 Directorio del script: {current_dir}")
    print(f"📁 Directorio padre: {parent_dir}")
    
    # 3. Verificar estructura de archivos
    print(f"\n📋 VERIFICANDO ESTRUCTURA:")
    
    main_py_path = os.path.join(parent_dir, 'main.py')
    print(f"🔍 Buscando main.py en: {main_py_path}")
    print(f"📄 main.py existe: {'✓ SÍ' if os.path.exists(main_py_path) else '❌ NO'}")
    
    # Verificar otros archivos importantes
    archivos_importantes = [
        'main.py',
        '__init__.py',
        'application',
        'domain', 
        'events',
        'infrastructure',
        'ports',
        'adapters'
    ]
    
    for archivo in archivos_importantes:
        ruta = os.path.join(parent_dir, archivo)
        existe = os.path.exists(ruta)
        tipo = "📁" if os.path.isdir(ruta) else "📄"
        estado = "✓" if existe else "❌"
        print(f"   {tipo} {archivo}: {estado}")
    
    # 4. Python PATH actual
    print(f"\n🛤️  PYTHON PATH ACTUAL:")
    for i, path in enumerate(sys.path):
        print(f"   {i+1}. {path}")
    
    # 5. Intentar diferentes estrategias de importación
    print(f"\n🔧 PRUEBAS DE IMPORTACIÓN:")
    
    # Estrategia 1: Agregar parent_dir al path
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)
        print(f"✓ Agregado al PATH: {parent_dir}")
    
    # Probar importación directa
    try:
        import main
        print("✅ import main: ÉXITO")
        
        # Verificar si tiene la función main
        if hasattr(main, 'main'):
            print("✅ main.main() disponible: SÍ")
        else:
            print("❌ main.main() disponible: NO")
            funciones = [attr for attr in dir(main) if not attr.startswith('_')]
            print(f"   Funciones disponibles: {funciones[:5]}...")  # Mostrar solo las primeras 5
            
    except ImportError as e:
        print(f"❌ import main: FALLÓ - {e}")
    
    # Estrategia 2: Importación con spec
    print(f"\n🔧 Probando importación con importlib:")
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("main", main_py_path)
        if spec and spec.loader:
            main_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(main_module)
            print("✅ importlib: ÉXITO")
            
            if hasattr(main_module, 'main'):
                print("✅ Función main disponible: SÍ")
            else:
                print("❌ Función main disponible: NO")
                
        else:
            print("❌ importlib: spec no creado")
            
    except Exception as e:
        print(f"❌ importlib: FALLÓ - {e}")
    
    return parent_dir, main_py_path

def ejecutar_con_diagnostico():
    """Ejecuta el ejemplo con diagnóstico completo."""
    
    parent_dir, main_py_path = diagnosticar_estructura()
    
    print(f"\n🚀 INTENTANDO EJECUTAR EL SISTEMA:")
    
    # Método 1: Importación normal
    try:
        import main
        print("✅ Módulo main importado correctamente")
        
        if hasattr(main, 'main'):
            print("🎯 Ejecutando main.main()...")
            result = main.main()
            print("✅ Ejecución completada exitosamente")
            return True
        else:
            print("❌ Función main no encontrada")
            return False
            
    except ImportError:
        print("⚠️ Importación normal falló, intentando método alternativo...")
        
        # Método 2: Ejecutar directamente el archivo
        try:
            print("🔄 Ejecutando main.py directamente...")
            
            # Cambiar al directorio correcto
            original_cwd = os.getcwd()
            os.chdir(parent_dir)
            
            try:
                import runpy
                runpy.run_path(main_py_path, run_name='__main__')
                print("✅ Ejecución directa completada")
                return True
                
            finally:
                os.chdir(original_cwd)
                
        except Exception as e:
            print(f"❌ Ejecución directa falló: {e}")
            return False
    
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

if __name__ == "__main__":
    ejecutar_con_diagnostico()
    