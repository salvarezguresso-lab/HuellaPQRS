# Especificación de requisitos

## Requisitos funcionales

| ID | Requisito |
|---|---|
| RF01 | Mostrar un menú en consola. |
| RF02 | Registrar peticiones, quejas, reclamos y sugerencias. |
| RF03 | Validar nombre, documento, teléfono, correo, dirección, fecha, asunto y descripción. |
| RF04 | Asignar un ID consecutivo independiente por cada archivo. |
| RF05 | Guardar cada tipo en su propio archivo .txt. |
| RF06 | Calcular la fecha máxima de respuesta (registro + 30 días). |
| RF07 | Cambiar el estado en orden: Registrada, En proceso, Solucionada. |
| RF08 | Consultar las PQRS activas y ver su radicado. |
| RF09 | Generar un radicado en TXT de 120 caracteres de ancho, sin la descripción y con "N/A" si no hay dirección. |
| RF10 | Calcular el promedio de días de respuesta. |
| RF11 | Mostrar: registros por tipo, por mascota, activas más antiguas, vencidas o por vencer y cumplimiento del plazo. |
| RF12 | Exportar las estadísticas a un archivo plano. |

## Requisitos no funcionales

| ID | Categoría | Requisito |
|---|---|---|
| RNF01 | Usabilidad | Menús numerados y repetición de la pregunta ante datos inválidos. |
| RNF02 | Compatibilidad | Python 3.8 o superior, sin librerías externas. |
| RNF03 | Rendimiento | Respuesta en menos de 2 segundos con hasta 1.000 registros. |
| RNF04 | Fiabilidad | La información se conserva al cerrar el programa. |
| RNF05 | Seguridad | Los datos se guardan solo en el equipo local; el acceso a la carpeta debe restringirse al administrador. |
| RNF06 | Mantenibilidad | Código separado en módulos: validaciones, archivos, radicado, reportes y menú. |
| RNF07 | Codificación | Archivos en UTF-8 para conservar tildes y ñ. |
