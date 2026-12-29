# Cómo contribuir

Describe una situación que el agente resuelva mal. Incluye una entrada ficticia, la respuesta que esperabas y una forma de detectar la regresión. Utiliza el [caso de la última plaza](examples/talleres/README.md) como referencia.

1. Edita el perfil de origen en `agents/`. Debe poder copiarse de forma independiente.
2. Conserva los identificadores de los casos al pasar de Producto a pruebas. Si cambia un límite entre roles, actualiza ambos perfiles.
3. Añade una prueba si cambia el ejemplo o una herramienta. Ejecuta `python3 tools/check.py` desde la raíz.
4. Revisa el diff y los archivos incluidos. Excluye historiales de conversaciones, datos de proyectos reales, credenciales, capturas privadas y perfiles generados.
5. En la PR incluye el efecto observable, una alternativa considerada y las comprobaciones realizadas.

Para comunicar información sensible usa el canal privado de los responsables del repositorio. Evita publicarla en una issue.
