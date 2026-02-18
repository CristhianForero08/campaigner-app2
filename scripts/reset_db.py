import os
import sys
import time

# Add project root to path
sys.path.append(os.getcwd())

from campaigner_core.infra.persistence import CampaignRepository

def reset_database():
    print("Leyendo directiva para Gestión de Base de Datos...")
    db_path = "campaigner.db"
    
    # 1. Verificar y Eliminar
    if os.path.exists(db_path):
        print(f"Eliminando base de datos existente: {db_path}")
        try:
            os.remove(db_path)
            print("Base de datos eliminada.")
        except PermissionError:
            print("Error: No se puede eliminar la base de datos. Puede estar en uso.")
            return
    else:
        print("No existe base de datos previa.")
        
    # 2. Inicializar (La clase CampaignRepository crea la DB en su constructor)
    print("Inicializando nueva base de datos...")
    try:
        repo = CampaignRepository()
        print("Base de datos creada y esquema inicializado correctamente.")
    except Exception as e:
        print(f"Error al inicializar la base de datos: {e}")
        return

    # 3. Verificar
    if os.path.exists(db_path):
        print(f"Verificación exitosa: {db_path} existe ({os.path.getsize(db_path)} bytes).")
    else:
        print("Error: El archivo de base de datos no se creó.")

if __name__ == "__main__":
    reset_database()
