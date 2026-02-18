# Directiva: Gestión de Base de Datos

## Objetivo
Administrar el ciclo de vida de la base de datos SQLite `campaigner.db`, incluyendo su creación, reinicio (reset) y migraciones básicas.

## Entradas (Inputs)
- Archivo de base de datos objetivo: `campaigner.db` (en la raíz).
- Módulo de persistencia: `campaigner_core.infra.persistence`.

## Pasos (Lógica)
1.  **Verificar existencia:** Comprobar si `campaigner.db` existe.
2.  **Eliminar (Reset):** Si el objetivo es un reset completo, eliminar el archivo `campaigner.db`.
3.  **Inicializar:** Instanciar `CampaignRepository` para que recree el esquema automáticamente (el `__init__` del repositorio maneja la creación de tablas).
4.  **Verificar:** Confirmar que el archivo se ha creado correctamente.

## Salidas (Outputs)
- Un archivo `campaigner.db` limpio y con el esquema actualizado.
- Logs indicando el éxito de la operación.

## Restricciones y Casos Borde (Memoria)
- **Nota:** Asegurarse de que ningún proceso esté bloqueando la base de datos antes de borrarla (aunque SQLite es un archivo, a veces los locks persisten).
- **Nota:** Al usar `CampaignRepository`, asegurarse de que el `PYTHONPATH` incluya la raíz del proyecto para importar `campaigner_core`.
