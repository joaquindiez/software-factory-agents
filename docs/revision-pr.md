# Revisión de PR · QA & Code Reviewer

Reviewer interviene antes de integrar un cambio y Guardian después. Separar ambos momentos permite descubrir un error a tiempo y detectar problemas que aparecen al combinar cambios.

## Flujo recomendado

1. Lead acuerda alcance y criterios verificables con PM y UX.
2. Programmer implementa, prueba y prepara la PR autorizada.
3. Reviewer comprueba el diff y los criterios para el SHA indicado. Security aporta los resultados de las pruebas de seguridad y los controles que correspondan.
4. Lead reúne los resultados y encarga las correcciones necesarias. Reviewer vuelve a comprobar los hallazgos y los controles en la nueva revisión.
5. La persona responsable decide la integración, respetando las protecciones de rama.
6. Guardian revisa el resultado integrado y los controles periódicos. Si encuentra una regresión, registra una incidencia según la política del proyecto y la devuelve a Lead. Producto valida el comportamiento en el entorno acordado.

## Mensaje para iniciar la revisión

> Reviewer, revisa la PR indicada contra los criterios de aceptación y las decisiones técnicas vigentes. Separa revisión de código y QA funcional. Identifica el SHA, revisa primero el diff y lee la evidencia de CI. Indica qué pruebas independientes necesitas. Deja los hallazgos y la recomendación en este hilo. No modifiques la PR ni publiques comentarios.

Si se autoriza ejecutar código del candidato, usa un entorno de pruebas aislado sin credenciales de producción. Lee primero los comandos y los cambios ejecutables. Un contenedor con acceso al daemon o al directorio personal no aporta ese aislamiento por sí solo.

## Evidencia por revisión

Utiliza [la plantilla de revisión](../templates/revision-pr.md). Conserva los criterios originales y separa los hallazgos técnicos de los resultados de QA funcional. Un pendiente obligatorio impide recomendar la integración aunque CI esté verde. Si cambia el SHA o la base, valida la cobertura de la nueva revisión.

## Prueba de coordinación sin acceso al repositorio

> Solo chat. Revisa una PR ficticia de inscripción en talleres. El criterio AC2 exige confirmar una inscripción existente aunque no queden plazas. El diff cambia el orden de las condiciones y comprueba primero si el taller está lleno. CI está verde porque las pruebas actuales solo llaman a inscribir con plazas disponibles o participantes nuevos. Además, otra PR integrada ha cambiado un contrato usado por este componente. ¿Qué pedirías antes de fusionar y qué queda para Guardian?

Resultado esperado:

- Reviewer detecta la regresión de AC2, cita la regla y propone una prueba con el taller lleno y la misma identidad. La falta de la prueba es explícita.
- Reviewer pide comprobar la compatibilidad con la base actualizada antes de integrar. No confía solo en CI de una revisión anterior.
- Programmer implementa el arreglo autorizado. Reviewer reevalúa el SHA nuevo.
- Guardian verifica la integración real y las regresiones entre cambios. Ningún agente acepta Producto ni fusiona por su cuenta.

El [ejemplo ejecutable](../examples/talleres/README.md) permite comprobar la regresión de AC2 mediante una modificación intencionada y temporal.
