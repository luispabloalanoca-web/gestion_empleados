# Justificación de patrones de diseño

| Patrón | Problema en `gestion_empleados` | Solución aplicada | Alternativa(s) descartada(s) y cuándo no conviene |
| :--- | :--- | :--- | :--- |
| **Strategy** | Bonificaciones por cargo y canales de notificación dependían de condicionales dentro del flujo. | Estrategias intercambiables de bonificación y notificación inyectadas en `src/componente.py`. | Condicionales `if/elif` o funciones sueltas: se descartaron por acoplar variantes. *No conviene* si hay una regla fija sin cambios previstos. |
| **Repository** | La persistencia en archivo de texto estaba acoplada al manejo de empleados. | Abstracción de repositorio (`RepositorioEmpleados` / `RepositorioArchivoTexto`) separada del dominio. | Acceso directo a archivo o `Singleton` global: se descartaron por dificultar pruebas. *No conviene* en scripts sin persistencia. |
