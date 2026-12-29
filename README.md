# Software Factory · Ocho agentes para desarrollar software en equipo

¿Cómo evitamos vender dos veces la última plaza de un taller? Producto define qué significa estar inscrito, UX explica qué verá quien llegue tarde y Desarrollo demuestra que dos peticiones simultáneas respetan el aforo. El Lead reúne esas decisiones en una entrega verificable.

Este repositorio contiene ocho perfiles de trabajo en español, un ejemplo ejecutable y plantillas para llevar una decisión de negocio desde la conversación hasta una prueba. Los perfiles se pueden copiar en Orca o adaptar a cualquier entorno que admita instrucciones persistentes. Funcionan con el modelo, lenguaje y flujo de ramas que elija tu equipo.

**[Probar el ejemplo](examples/talleres/README.md) · [Configurar un proyecto](docs/uso.md) · [Revisar el diseño](docs/diseno.md)**

## Empieza en el chat

1. Crea los seis miembros del grupo **Software Factory**. Copia en cada uno el contenido del enlace correspondiente. En Orca usa el editor del alma del bot y elige **Lead** como respuesta por defecto en el grupo.
2. Incluye **Security** para configurar los controles y **Reviewer** (QA & Code Reviewer) para revisar las PR antes de integrarlas. Deja **Triage** y **Guardian** en chats propios. Puedes incorporarlos cuando haya incidencias y resultados de pruebas que revisar.
3. Prueba este encargo en un hilo nuevo, sin dar acceso al repositorio.

> Solo chat. Queda una plaza en un taller. Dos personas intentan inscribirse a la vez. Una pierde la conexión y repite la petición. PM debe aclarar qué cuenta como inscripción. Pide a UX los mensajes y a Programmer las pruebas. Devuélveme una decisión, los casos de aceptación y la duda que tendría que resolver Producto. Si no puedes contactar con un rol, deja su pregunta pendiente. No ejecutes comandos ni publiques nada.

Comprueba que el resultado distingue un reintento de una persona ya inscrita de la petición de una persona distinta. Contrasta las respuestas con el [caso resuelto](examples/talleres/README.md).

## El equipo

| Perfil listo para copiar | Cuándo interviene | Qué devuelve |
|---|---|---|
| [Lead](agents/lead/SOUL.md) | Coordina una entrega o revisa un cambio | Decisiones, dependencias, pruebas y bloqueos |
| [PM](agents/pm/SOUL.md) | Hay una necesidad o una regla ambigua | Lenguaje del negocio, entregas verticales y ejemplos |
| [UX](agents/ux/SOUL.md) | Cambia lo que una persona ve o hace | Flujo, textos, recuperación y comprobación con teclado |
| [Programmer](agents/programmer/SOUL.md) | Se necesita viabilidad, diagnóstico o implementación | Cambio mínimo probado, evidencia y límites |
| [Security](agents/security/SOUL.md) | Hay riesgos de seguridad o controles que configurar | Escáneres reproducibles, política de CI y hallazgos |
| [Reviewer](agents/reviewer/SOUL.md) | Una PR necesita revisión técnica y QA funcional antes de integrarse | Hallazgos, matriz de aceptación y recomendación de integración |
| [Triage](agents/triage/SOUL.md) | Hay que elegir qué atender primero | Prioridad justificada y siguiente acción |
| [Guardian](agents/guardian/SOUL.md) | Se revisa una integración o una ronda de calidad | Resultados por versión, cobertura y hallazgos |

Cada perfil es autónomo. Lead, PM, UX, Programmer, Security y Reviewer comparten el hilo de una entrega. Triage lee incidencias y Guardian revisa la integración real y las rondas periódicas de forma independiente. Reviewer examina el candidato antes del merge. La persona responsable decide qué se implementa, se fusiona o se publica.

## Qué principios aplicamos

- **Domain-Driven Design.** Antes de nombrar clases, acordamos términos, límites y reglas con quien conoce el negocio. Una inscripción existe aunque se pierda la respuesta de red.
- **Clean Architecture.** La regla de aforo se prueba sin servidor ni base de datos. El adaptador de persistencia protege la actualización concurrente.
- **Clean Code.** Un nombre debe explicar la decisión. Una prueba debe mostrar qué rompería un cambio. Cada abstracción se justifica por un problema observable.

## Utilizarlo en un proyecto

Puedes pegar los perfiles tal cual. Para añadir contexto local reutilizable, copia [PROJECT.example.md](PROJECT.example.md) a `PROJECT.local.md`, edítalo y ejecuta desde la raíz con Python 3.10 o posterior.

```sh
python3 tools/prepare.py
```

El resultado son ocho perfiles personalizados bajo `build/agents/`. Copia el perfil generado al bot correspondiente. El script solo escribe en local y no conecta con servicios. Los perfiles originales y los generados son alternativas. Usa uno por rol.

## Verificar el paquete

```sh
python3 tools/check.py
```

El comando comprueba los perfiles, enlaces relativos, preparación local y ejemplo. Solo utiliza la biblioteca estándar de Python. El resto del kit se puede utilizar sin Python.

## Material para el equipo

- [Uso, permisos y ejemplos de conversación](docs/uso.md)
- [Guía de diseño y revisión](docs/diseno.md)
- [Revisión independiente de PR y QA](docs/revision-pr.md) · [Matriz de revisión](templates/revision-pr.md)
- [DevSecOps con Trivy, Semgrep y Docker](docs/seguridad.md)
- [Mapa de contexto](templates/contexto.md) · [Decisión de arquitectura](templates/adr.md) · [Traspaso entre roles](templates/traspaso.md)
- [Solicitud de funcionalidad](.github/ISSUE_TEMPLATE/feature.md) · [Informe de fallo](.github/ISSUE_TEMPLATE/bug.md) · [Pull request](.github/pull_request_template.md)
- [Contribuir](CONTRIBUTING.md)

Los perfiles describen cómo colaborar. Las herramientas de acceso, permisos, automatizaciones y aprobaciones se configuran en el entorno de cada equipo.
