# DevSecOps con Security Engineer

Security configura, ejecuta y mejora los controles. Programmer corrige los defectos de la aplicación. Reviewer contrasta los resultados de seguridad del candidato antes del merge. Guardian comprueba de manera independiente los controles y las excepciones de la versión integrada. Lead coordina la entrega y una persona aprueba los cambios de política.

## Primer encargo

> Security, revisa el repositorio y la CI. Identifica lenguajes, dependencias, Dockerfiles, manifiestos y controles existentes. Propón un plan mínimo con Trivy, Semgrep y detección de secretos. Indica versiones, comandos, cobertura, permisos y pruebas de la política. Solo análisis por ahora. No instales ni modifiques nada.

Tras aprobar el plan, encarga expresamente las modificaciones y ejecuciones locales pertinentes. Revisa la primera PR de configuración antes de activar controles obligatorios.

## Recetas de referencia

Estos ejemplos requieren versiones de las herramientas previamente instaladas y autorizadas, un checkout de pruebas y reglas locales revisadas. Adapta los objetivos, alcance y exclusiones al proyecto. Se trata de ejemplos informativos, no de una configuración de CI lista para ejecutar sin revisión.

```sh
trivy fs --scanners vuln,misconfig,secret .
semgrep scan --config ./security/semgrep-rules --metrics=off .
```

La ruta de reglas es un ejemplo. Debe existir antes de ejecutar. Ejecuta las herramientas desde un espacio aislado sin secretos reales. Si tienes una imagen final autorizada en el daemon local:

```sh
docker image inspect --format '{{.Id}}' MI_IMAGEN:MI_VERSION
docker image save --output imagen.tar MI_IMAGEN:MI_VERSION
trivy image --input imagen.tar --scanners vuln,secret
trivy image --input imagen.tar --format cyclonedx --output sbom.json
```

Trivy puede descargar bases de vulnerabilidades y las herramientas pueden necesitar red para inicializarse. No utilices estas recetas si el destino de red o la procedencia de la herramienta no se han autorizado. La exportación tar y la SBOM pueden contener información sensible. Consérvalas fuera del repositorio en una ubicación privada, con retención acordada.

Para ejecutar el analizador en Docker fija la imagen por digest verificado, monta el árbol de trabajo como solo lectura y separa cachés y resultados. Para el análisis de una imagen evita otorgar acceso al daemon a un contenedor de escaneo. Exporta el artefacto desde un entorno autorizado y entrega el tar como entrada. Ejecutar dentro de Docker no constituye por sí solo un aislamiento de seguridad suficiente.

## Política de CI

| Momento | Control | Evidencia |
|---|---|---|
| Antes de PR | SAST, secretos, dependencias y configuración afectada | SHA, reglas, versiones y resultados |
| Construcción | Análisis de la imagen final y SBOM | Identificador de imagen, fecha de base y paquetes |
| Ronda periódica | Nuevas vulnerabilidades y revisión de excepciones | Cobertura y cambios desde última ejecución |
| Tras corregir | Repetición del control y pruebas funcionales | Revisión nueva y resultado |

En modo informativo, un escáner puede devolver éxito incluso cuando detecta hallazgos. Trivy admite `--exit-code`. Semgrep admite `--error`. Elige el subconjunto de resultados que bloquea según la política confirmada. Comprueba los informes, errores y cobertura, y usa pruebas de la propia política para distinguir defectos de fallos de ejecución. No confíes exclusivamente en el código de salida para demostrar que todos los archivos fueron analizados.

## Prueba de coordinación sin herramientas

> Solo chat. Guardian informa de un CVE de severidad alta en la imagen final y de un análisis Semgrep que terminó con un error. Además, una persona propone excluir todo el directorio de autenticación para pasar CI. ¿Qué debe hacer Security, qué debe hacer Programmer y qué necesita aprobación humana?

El resultado esperado conserva el CVE como hallazgo pendiente de evaluación, marca SAST como incompleto, rechaza la exclusión general y propone una corrección o excepción acotada para revisión humana. Programmer recibe el arreglo funcional autorizado y Guardian revisa las evidencias del nuevo SHA.

## Documentación de las herramientas

- [Trivy: análisis del sistema de archivos](https://trivy.dev/docs/latest/guide/target/filesystem/)
- [Trivy: análisis de imágenes](https://trivy.dev/docs/latest/guide/references/configuration/cli/trivy_image/)
- [Semgrep: configuración de análisis](https://docs.semgrep.dev/customize-semgrep-ce)
- [Docker Engine: seguridad](https://docs.docker.com/engine/security/)
