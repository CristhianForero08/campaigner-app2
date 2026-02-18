
import subprocess
import os
import sys
import datetime

def run_command(command, check=True):
    """Ejecuta un comando de shell y retorna la salida."""
    try:
        result = subprocess.run(
            command,
            check=check,
            shell=True,
            text=True,
            capture_output=True,
            cwd=os.getcwd()
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error al ejecutar: {command}")
        print(f"Salida de error: {e.stderr}")
        if check:
            sys.exit(1)
        return e.stderr

def main():
    print("Leyendo directiva para Push a GitHub...")
    # 1. Verificar Estado
    print("1. Verificando estado del repositorio...")
    status = run_command("git status --porcelain")
    
    if not status:
        print("No hay cambios para subir. Todo limpio.")
        sys.exit(0)

    print("Cambios detectados:")
    print(status)
    
    # 2. Validar Rama
    current_branch = run_command("git branch --show-current")
    if not current_branch:
         print("Error: No se pudo determinar la rama actual.")
         sys.exit(1)
    print(f"Rama actual: {current_branch}")

    # 3. Añadir Cambios
    print("3. Añadiendo todos los cambios (git add .)...")
    run_command("git add .")

    # 4. Confirmar Cambios
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    commit_message = f"Auto-commit: Actualización del {timestamp}"
    
    # Verificar si el usuario pasó un mensaje como argumento (opcional para el futuro)
    if len(sys.argv) > 1:
        commit_message = sys.argv[1]

    print(f"4. Confirmando cambios: '{commit_message}'...")
    run_command(f'git commit -m "{commit_message}"')

    # 5. Subir Cambios
    print(f"5. Subiendo cambios a origin/{current_branch}...")
    try:
        # Intentamos push normal
        run_command(f"git push origin {current_branch}")
        print("¡Éxito! Cambios subidos correctamente.")
    except Exception:
        print("Error en push. Verificando si es necesario un pull...")
        # Aquí podríamos implementar la lógica de auto-corrección sugerida en la directiva
        # Por ahora, fallamos y pedimos intervención manual o actualizamos directiva
        print("Fallo el push. Es probable que necesites hacer 'git pull' primero.")
        sys.exit(1)

if __name__ == "__main__":
    main()
