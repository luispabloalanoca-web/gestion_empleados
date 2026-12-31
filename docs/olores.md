# Revisión de olores y refactorización

- **Condicionales rígidos por cargo:** reemplazados por estrategias de bonificación desacopladas en `src/componente.py`.
- **Selección de canal por texto y errores silenciosos:** sustituida por estrategias de notificación inyectadas y validación explícita de mensajes.
- **Dependencias concretas en el coordinador:** resueltas mediante inyección por constructor (DIP) para facilitar pruebas y extensión.
