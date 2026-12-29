# Guía de diseño y revisión

Reviewer aplica estas preguntas a cada PR antes de integrarla. Lead coordina la decisión y Guardian comprueba el producto integrado. Usa las preguntas que afectan al cambio. Pide evidencia de una consecuencia antes de solicitar una reestructuración.

## Domain-Driven Design

Empieza por una frase que el negocio pueda confirmar. «Un participante inscrito conserva su plaza aunque repita la solicitud cuando el taller esté lleno». Esa frase fija el vocabulario, un caso límite y una prueba. La elección de clases viene después.

| Pregunta | Decisión de diseño | Señal que justifica revisarla |
|---|---|---|
| ¿Dónde cambia el significado de una palabra? | Define un contexto delimitado y su glosario local | Dos equipos aplican reglas distintas al mismo término |
| ¿Qué contexto tiene la última palabra? | Documenta proveedor, consumidor, contrato y traducción | Un cambio externo obliga a cambiar el modelo interno |
| ¿Qué debe seguir siendo cierto al guardar? | Protege la regla dentro del agregado más pequeño posible | Una segunda vía de escritura puede saltarse la regla |
| ¿Importa la identidad a lo largo del tiempo? | Usa entidad para identidad estable y objeto de valor para igualdad por contenido | Se comparan importes sin considerar moneda |
| ¿Dónde vive una operación que no pertenece a una entidad? | Usa una función o servicio de dominio con nombre del negocio | Se reparte la misma política entre varios controladores |
| ¿Puede haber demora entre dos resultados? | Aclara consistencia, reintentos y compensación | Un fallo parcial deja al usuario sin saber qué ocurrió |

Un contexto delimitado puede ocupar un módulo dentro de una aplicación. Una frontera de despliegue necesita una razón operativa independiente. Cuando la integración sea compleja, traduce el contrato externo en un adaptador en vez de adoptar su vocabulario en todo el modelo.

Los eventos describen hechos pasados que interesan a otros consumidores. Antes de publicarlos identifica el consumidor, qué pasa si se pierden o se repiten y cómo se garantiza el registro del hecho junto con el cambio. Si nadie necesita reaccionar, basta el resultado del caso de uso.

## Clean Architecture

Para revisar la dirección de las dependencias, pregunta qué importaciones quedarían al sustituir la interfaz, el almacenamiento o el proveedor externo.

| Lugar | Responsabilidad | Prueba de diseño |
|---|---|---|
| Dominio | Reglas, lenguaje, identidad, valores e invariantes | Ejecuta ejemplos de negocio sin base de datos ni red |
| Aplicación | Orquesta la intención, los permisos y las fronteras de operación | Un adaptador de prueba permite reproducir errores y reintentos |
| Adaptadores | Traducen protocolo, persistencia y servicios | El adaptador real cumple el contrato y respeta atomicidad |
| Composición | Conecta las implementaciones y la configuración | Una prueba de arranque comprueba que las piezas encajan |

El flujo de ejecución puede salir hacia una base de datos. El contrato que necesita el caso de uso pertenece al interior. Evita que una entidad dependa de códigos HTTP, sesiones de base de datos o formatos de proveedores. Un puerto aporta valor cuando protege esa independencia o expresa una garantía, como la actualización atómica del [ejemplo](../examples/talleres/README.md).

## Clean Code

- ¿El nombre identifica la decisión o solo repite el tipo? Lee la llamada sin mirar la implementación.
- ¿La función mezcla una política con la forma de imprimir, guardar o enviar su resultado? Separa lo que cambia por motivos distintos.
- ¿Dos bloques coinciden porque expresan la misma regla o por casualidad? Extrae una única política solo en el primer caso.
- ¿Un error de negocio puede distinguirse de un fallo técnico? Prueba qué se conserva después del fallo.
- ¿La prueba describe un comportamiento o copia cada llamada interna? Refactoriza sin cambiar el resultado y comprueba qué pruebas se rompen.
- ¿La PR incluye cambios ajenos? Separa el reformateo y las limpiezas oportunistas cuando dificulten revisar el comportamiento.

## Cuándo parar

Para corregir una errata, basta el cambio de texto y la comprobación correspondiente. Para un informe de lectura puede bastar una consulta y una proyección. Para mover dinero entre cuentas, la consistencia, la identidad de la operación y la recuperación ante fallos requieren decisiones explícitas. La complejidad del diseño debe corresponder al riesgo de incumplir una regla.

## Para profundizar

- [The Clean Architecture · Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [Bounded Context · Martin Fowler](https://martinfowler.com/bliki/BoundedContext.html)
- [Ubiquitous Language · Martin Fowler](https://martinfowler.com/bliki/UbiquitousLanguage.html)
- [Value Object · Martin Fowler](https://martinfowler.com/bliki/ValueObject.html)
