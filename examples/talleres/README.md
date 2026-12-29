# Talleres · ¿Quién se queda la última plaza?

Una asociación ofrece talleres gratuitos. Dos personas ven la última plaza libre. Una envía la solicitud, pierde la conexión y vuelve a intentarlo. ¿Qué debe contestar el sistema si su primera solicitud sí llegó?

## 1. PM fija el significado

**Decisión del ejemplo.** La inscripción queda confirmada cuando se registra, aunque la persona no llegue a ver la respuesta. Repetirla con la misma identidad y el mismo taller devuelve confirmación. Un taller lleno rechaza únicamente a participantes nuevos.

| Término | Significado en Inscripciones |
|---|---|
| Taller | Edición concreta con código y aforo propios |
| Participante | Identidad estable, ya autenticada fuera del ejemplo |
| Plaza | Unidad de capacidad del taller |
| Inscripción | Pertenencia confirmada de una persona al taller |

El contexto **Catálogo** puede mostrar una estimación de plazas que cambie entre la lectura y el envío. El contexto **Inscripciones** toma la decisión definitiva. El ejemplo implementa solo el segundo. Quedan fuera pagos, listas de espera, cancelaciones, autenticación e interfaz web.

## 2. Lead delimita la entrega

**Una entrega vertical.** Una persona solicita su plaza y recibe confirmación o un rechazo comprensible. La misma decisión debe funcionar al reintentar y bajo concurrencia. No tiene sentido publicar primero una versión que permita sobrepasar el aforo.

| Caso | Dado | Cuando | Entonces |
|---|---|---|---|
| AC1 | Queda una plaza | Una persona nueva la solicita | Queda inscrita |
| AC2 | La persona ya está inscrita | Repite la solicitud incluso sin plazas libres | Sigue confirmada una sola vez |
| AC3 | El taller está lleno | Otra persona solicita una plaza | Se rechaza sin modificar el grupo |
| AC4 | Solo queda una plaza | Compiten dos personas distintas | Una se confirma y otra recibe el rechazo |

**Invariantes.** El número de inscritos nunca supera el aforo. Cada identidad ocupa como máximo una plaza por taller. El agregado `Taller` concentra estas reglas. La decisión y la escritura deben formar una operación indivisible.

## 3. UX propone el comportamiento

| Situación | Texto | Recuperación |
|---|---|---|
| AC1 y AC2 | «Tu plaza está confirmada» | Ofrecer «Ver mi inscripción» |
| AC3 y AC4, persona sin plaza | «El taller se ha llenado» | Conservar el resto de la búsqueda y ofrecer «Ver otros talleres» |
| Se pierde la respuesta | «Aún no hemos podido confirmar tu plaza» | Ofrecer «Volver a comprobar» con la misma identidad y taller |

Anunciar el resultado a las tecnologías de asistencia. Si desaparece la acción activa, mover el foco al resultado o a la siguiente acción. Esta tabla es una especificación de UX pendiente de comprobar en una interfaz.

## 4. Programmer implementa el caso

| Archivo | Decisión |
|---|---|
| [dominio.py](talleres/dominio.py) | Comprueba primero la inscripción existente y después el aforo. El estado es inmutable. |
| [aplicacion.py](talleres/aplicacion.py) | El caso de uso pide una actualización atómica al puerto `Talleres`. |
| [memoria.py](talleres/memoria.py) | El adaptador protege lectura, decisión y escritura con un mismo bloqueo. |
| [test_inscripciones.py](tests/test_inscripciones.py) | Verifica reglas, errores y dos peticiones concurrentes. |
| [test_dependencias.py](tests/test_dependencias.py) | Comprueba los imports estáticos permitidos en el núcleo de este ejemplo. |

Ejecuta estos comandos desde la raíz del repositorio con Python 3.10 o posterior.

```sh
cd examples/talleres
python3 -m unittest discover -s tests -v
```

**Prueba de aprendizaje.** En una copia de trabajo, invierte el orden de las dos condiciones de `inscribir` en el dominio. AC2 detectará que la persona inscrita recibe un rechazo al reintentar. Restaura el orden y comprueba el resultado. Una buena prueba muestra por qué la decisión importa.

## 5. Reviewer comprueba el candidato

Sobre la versión que se propone integrar, Reviewer contrasta AC1–AC4 con el diff, los resultados y el entorno de ejecución. Si se invierte el orden de las condiciones, AC2 debe fallar. El veredicto recomienda corregir y volver a revisar la nueva versión. Una persona decide si se integra. Consulta la [guía de revisión](../../docs/revision-pr.md).

## 6. Guardian y Triage interpretan la integración

Guardian debería indicar qué versión del código examinó y qué pruebas ejecutó. El bloqueo en memoria coordina hilos de una única instancia. Dos procesos o dos réplicas necesitan una garantía compartida, por ejemplo una transacción con control de concurrencia en el adaptador persistente. Habría que repetir AC4 con conexiones independientes y comprobar el estado almacenado. Tampoco se validan aquí HTTP ni la interfaz.

Si AC2 falla y hay dos informes sobre el mismo cambio y la misma causa, Triage conserva ambos enlaces y propone una sola investigación. La pérdida de la respuesta es el síntoma. El defecto reproducible es rechazar a una persona que ya tiene plaza.

**Siguiente ejercicio.** Permite cancelar una inscripción. Antes de programar, decide qué significa repetir una cancelación y qué ocurre si llega tarde una petición de inscripción anterior. La identidad de la persona podría dejar de bastar para distinguir intenciones.
