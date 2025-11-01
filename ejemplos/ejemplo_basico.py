"""
Ejemplo básico: encendido del sistema y navegación simple.
"""
# Importamos main del sistema
try:
    from main import main
    print(" Importación exitosa de main")
except ImportError as e:
    print(f" Error al importar: {e}")
    print("Asegúrate de que 'navegacion_invidentes' esté en el PYTHONPATH")
    exit(1)

def ejecutar():
    print("\n Ejecutando ejemplo básico del sistema de navegación")
    print("Este ejemplo inicia el sistema con configuración predeterminada.")
    main()

if __name__ == "__main__":
    ejecutar()
    