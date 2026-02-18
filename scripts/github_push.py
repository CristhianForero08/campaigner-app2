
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
    TARGET_REMOTE = "https://github.com/CristhianForero08/campaigner-app2.git"

    print("Leyendo directiva para Push a GitHub...")
    
    # 0. Configurar Remote (Paso Nuevo: 'Desde Ceros')
    print(f"0. Configurando remote origin a: {TARGET_REMOTE}")
    try:
        # Intentamos set-url primero (si ya existe)
        run_command(f"git remote set-url origin {TARGET_REMOTE}")
    except Exception:
        # Si falla (ej. no existe origin), lo añadimos
        run_command(f"git remote add origin {TARGET_REMOTE}", check=False)
    
    # Verificar que quedó bien
    current_remote = run_command("git remote get-url origin")
    print(f"Remote actual: {current_remote}")

    # 1.0 Obtener Rama Actual
    current_branch = run_command("git branch --show-current")
    if not current_branch:
         print("Error: No se pudo determinar la rama actual.")
         sys.exit(1)
    print(f"Rama actual: {current_branch}")

    # 1. Verificar Estado
    print("1. Verificando estado del repositorio...")
    status = run_command("git status --porcelain")
    
    # 1.1 Verificar si tenemos commits sin subir
    # Primero hacemos fetch para tener la info actualizada del remoto
    print("   Sincronizando con remote (git fetch)...")
    run_command("git fetch origin", check=False)
    
    # Revisamos si nuestra rama está adelantada a origin
    unpushed_commits = run_command(f"git log origin/{current_branch}..HEAD --oneline", check=False)

    if not status and not unpushed_commits:
        print("No hay cambios para subir (ni locales ni commits pendientes). Todo limpio.")
        sys.exit(0)

    if status:
        print("Cambios detectados en working directory:")
        print(status)
        
        # 3. Añadir Cambios
        print("3. Añadiendo todos los cambios (git add .)...")
        run_command("git add .")

        # 4. Confirmar Cambios
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        commit_message = f"Auto-commit: Actualización del {timestamp}"
        
        # Verificar si el usuario pasó un mensaje como argumento
        if len(sys.argv) > 1:
            commit_message = sys.argv[1]

        print(f"4. Confirmando cambios: '{commit_message}'...")
        run_command(f'git commit -m "{commit_message}"')
    else:
        print("No hay cambios locales, pero sí commits pendientes por subir.")

    # 5. Subir Cambios

    # 5. Subir Cambios
    print(f"5. Subiendo cambios a origin/{current_branch}...")
    try:
        # Intentamos push normal
        run_command(f"git push origin {current_branch}")
        print("¡Éxito! Cambios subidos correctamente.")
    except Exception as e:
        # Recuperamos el error capturado en run_command (que ahora devuelve stderr si check=False, pero aquí falla antes)
        # Re-implementamos la captura para ser más específicos
        result = subprocess.run(
            f"git push origin {current_branch}",
            shell=True,
            text=True,
            capture_output=True,
            cwd=os.getcwd()
        )
        if result.returncode != 0:
            print(f"Error en push (Código {result.returncode}):")
            print(result.stderr)
            
            if "403" in result.stderr:
                print("\n[DIAGNÓSTICO] Error 403: Problema de autenticación/permisos.")
                print("Por favor, verifica tus credenciales o token (PAT).")
                print("Intenta ejecutar 'git credential-manager diagnose' si está disponible.")
            elif "fetch first" in result.stderr:
                print("\n[DIAGNÓSTICO] El remoto tiene cambios que no tienes localmente.")
                print("Intenta hacer 'git pull --rebase' antes de subir.")
                
            sys.exit(1)

if __name__ == "__main__":
    main()
