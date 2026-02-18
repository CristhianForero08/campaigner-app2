# Directiva: Push a GitHub

## Objetivo
Automatizar el proceso de subir cambios locales al repositorio remoto de GitHub para asegurar que el código esté siempre respaldado y actualizado.

## Entradas (Inputs)
- Repositorio local con cambios pendientes (modificados o nuevos archivos).
- Acceso configurado a GitHub (SSH o Credential Manager).
- Mensaje de commit (opcional, generado automáticamente si no se provee).

## Pasos (Lógica)
1.  **Verificar Estado**:
    - Ejecutar `git fetch origin` para actualizar referencias.
    - Verificar si hay cambios locales (`git status`).
    - Verificar si hay commits pendientes de subir (`git log origin/main..HEAD`).
    - Si no hay ninguno, salir exitosamente.
2.  **Validar Remote**: Asegurarse de que el remote `origin` apunte al repositorio correcto.
3.  **Validar Rama**: Identificar la rama actual (generalmente `main` o `master`).
3.  **Añadir Cambios**: Ejecutar `git add .` para incluir todos los cambios.
4.  **Confirmar Cambios (Commit)**:
    - Generar un mensaje de commit con timestamp si no se provee uno específico.
    - Ejecutar `git commit -m "[mensaje]"`.
5.  **Subir Cambios (Push)**:
    - Ejecutar `git push origin [rama_actual]`.
6.  **Verificar Salida**: Confirmar que el comando push fue exitoso (código de salida 0).

## Salidas (Outputs)
- Cambios reflejados en el repositorio remoto.
- Mensaje de confirmación en consola.

## Restricciones y Casos Borde (Memoria)
- **Nota**: Si `git push` falla por falta de sincronización (cambios remotos no traídos), el script debe fallar y sugerir un `git pull --rebase`. No forzar el push (`--force`) automáticamente.
- **Advertencia**: No subir archivos sensibles. Asegurarse de que `.gitignore` esté configurado correctamente antes de ejecutar.
- **Autenticación**: Si se recibe un error 403 (Forbidden), verificar las credenciales locales o el token de acceso personal (PAT). El script no puede resolver problemas de autenticación interactiva.
- **Conflicto de Credenciales**: Si el error dice "Permission to ... denied to [usuario_incorrecto]", significa que Git está usando credenciales cacheadas de otra cuenta (Credential Manager). **Cambiar el remote no soluciona esto**. Se debe limpiar el Credential Manager de Windows:
    1.  Panel de Control -> Cuentas de Usuario -> Administrador de Credenciales.
    2.  Credenciales de Windows -> Buscar `git:https://github.com`.
    3.  Eliminar o Editar la entrada para poner el usuario correcto.
