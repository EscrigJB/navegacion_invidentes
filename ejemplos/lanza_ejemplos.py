"""
Lanzador de ejemplos: ejecuta todos los ejemplos secuencialmente.
Ideal para demostraciones o pruebas automáticas.
"""
import subprocess
import sys
import os

# Lista de ejemplos a ejecutar
EJEMPLOS = [
    "ejemplo_basico.py",
    "ejemplo_navilens.py",
    "ejemplo_salud.py",
    "ejemplo_degradado.py",
    "ejemplo_ruta_grabada.py"
]

def main():
    print(" Lanzador de Ejemplos del Sistema de Navegación")
    print("==================================================")
    
    # Verificar que la carpeta actual es correcta
    if not os.path.exists("ejemplo_basico.py"):
        print(" Error: No se encontraron los archivos de ejemplo.")
        print("Asegúrate de estar en la carpeta 'ejemplos/'.")
        return 1
    
    for ejemplo in EJEMPLOS:
        print("\n" + "="*60)
        print(f"  Ejecutando: {ejemplo}")
        print("="*60)
        
        try:
            # Ejecutar el ejemplo como un proceso independiente
            resultado = subprocess.run([sys.executable, ejemplo], 
                                     capture_output=True, 
                                     text=True, 
                                     timeout=30)  # 30 segundos máximo
            
            # Mostrar salida
            print(resultado.stdout)
            if resultado.stderr:
                print("  Errores:")
                print(resultado.stderr)
            
            if resultado.returncode == 0:
                print(f" {ejemplo} ejecutado con éxito")
            else:
                print(f" {ejemplo} falló con código {resultado.returncode}")
                
        except subprocess.TimeoutExpired:
            print(f" {ejemplo} excedió el tiempo de ejecución (30s)")
        except Exception as e:
            print(f" Error al ejecutar {ejemplo}: {e}")
    
    print("\n Todos los ejemplos han sido ejecutados.")
    return 0

if __name__ == "__main__":
    exit(main())
