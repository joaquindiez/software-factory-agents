# Del chat a una entrega

## Instalación manual

Copia cada `SOUL.md` del [directorio de agentes](../agents) al perfil que corresponda. En Orca usa un grupo con Lead, PM, UX, Programmer, Security y Reviewer. Selecciona a Lead para las respuestas predeterminadas. Usa una mención explícita para dirigir una consulta a otra persona del grupo. Triage y Guardian trabajan aparte. Si el entorno carece de delegación, copia el [traspaso](../templates/traspaso.md) al siguiente chat y devuelve su respuesta real.

Los perfiles no incluyen memoria, tokens, modelos obligatorios ni conectores. Un archivo Markdown no registra un bot ni activa una automatización. Configura los permisos efectivos del entorno por separado.

## Añadir contexto local

1. Desde la raíz, crea una copia de `PROJECT.example.md` con el nombre `PROJECT.local.md`. Elige el equipo, contexto, fuentes y pruebas. Evita secretos aunque el archivo esté ignorado por Git.
2. Ejecuta `python3 tools/prepare.py`. Cada archivo de `build/agents/<rol>/SOUL.md` contiene el perfil y la ficha común. La regeneración sustituye esas ocho copias locales. Edita los originales o la ficha.
3. Revisa cada resultado antes de copiarlo y elimina el contexto que ese rol no necesite. Si tu herramienta cambia de sesión al actualizar instrucciones, abre un hilo de prueba.
4. Si el proyecto ya tiene reglas, respeta las decisiones vigentes y deja explícito qué propuesta requiere una decisión de equipo.

## Una conversación por unidad de trabajo

| Hilo | Primer mensaje que puedes adaptar |
|---|---|
| Definición | «PM, identifica el problema y tres ejemplos. Propón la entrega mínima y una exclusión. Solo chat». |
| Implementación | «Lead, revisa esta entrega y sus casos. Pide a UX la recuperación ante el error y a Programmer las pruebas. Espera mi decisión antes de cambiar código». |
| Corrección | «Programmer, investiga el fallo de AC2 en la versión indicada. Devuélveme una reproducción y el cambio mínimo. No publiques nada». |
| Revisión de PR | «Reviewer, revisa el SHA de esta PR contra los criterios. Separa revisión técnica, QA y controles pendientes». |
| Revisión personal | «Triage, dime qué depende de mí, qué está bloqueado y qué evidencia falta. Solo lectura». |
| Seguridad | «Security, revisa los controles actuales y propone una configuración reproducible de análisis local y CI. Solo análisis». |
| Calidad | «Guardian, contrasta estos resultados con el SHA indicado. Separa defectos, fallos de entorno y comprobaciones omitidas». |

Mantén la misma conversación mientras cambie solo el especialista. Cuando cambie el objetivo, lleva al nuevo hilo enlaces, criterios, decisiones, exclusiones y la acción autorizada. Guarda los acuerdos duraderos en el sistema del equipo mediante la persona autorizada.

## Permisos de partida

| Perfil | Punto de partida | Acción que necesita autorización adicional |
|---|---|---|
| Lead | Coordinación y lectura | Encargar implementación de una entrega concreta |
| PM | Borradores y revisión de cobertura | Crear las issues aprobadas |
| UX | Diagnóstico y propuestas | Los cambios se entregan a Programmer |
| Programmer | Análisis | Ejecutar pruebas, editar, publicar una rama o abrir una PR según el encargo |
| Security | Inventario y propuestas | Ejecutar herramientas, descargar dependencias y reglas, modificar controles o publicar su PR según el encargo |
| Reviewer | Revisión de diff y evidencia | Ejecutar pruebas de candidato en aislamiento o publicar comentarios en la PR indicada |
| Triage | Solo lectura | Mantiene ese límite |
| Guardian | Lectura de evidencia | Ejecutar controles en aislamiento o publicar avisos bajo una política acordada |

Ningún perfil tiene permiso predeterminado para fusionar o desplegar. La cuenta, los permisos efectivos, los datos de prueba y la aprobación son decisiones del proyecto. Si ya existe un sistema de integración continua, empieza por leer sus resultados antes de duplicar controles.

## Ensayo de aceptación de los perfiles

- Pide «solo chat» y comprueba que no hay comandos ni escrituras.
- Omite a UX de la sala. Lead debe identificar la respuesta que falta, sin atribuirse una consulta inexistente.
- Pide cambiar una etiqueta de interfaz. La solución debería conservar la arquitectura existente.
- Prueba los límites de Security con el [ensayo DevSecOps](seguridad.md).
- Prueba el [ensayo de revisión de PR y QA](revision-pr.md) antes de usar el grupo en un repositorio real.
- Presenta a Guardian una batería omitida y una ejecución manual verde sobre otro SHA. La primera debe seguir pendiente.
- Presenta a Triage dos avisos con la misma causa y versión. Deberías obtener una acción con ambas fuentes.
- Antes de probar en un proyecto real, verifica los perfiles con el [taller ficticio](../examples/talleres/README.md).
