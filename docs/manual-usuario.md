# Manual de usuario

## Iniciar
1. Instalar Python 3.8 o superior.
2. Abrir una terminal en la carpeta del proyecto.
3. Ejecutar `python src/main.py`.

En Windows también se puede abrir con doble clic el archivo `ejecutar.bat`.

En los menús se escribe el número de la opción y se presiona Enter.

## 1. Registrar PQRS
Elegir el tipo y responder cada pregunta. Si un dato no es válido, se pide de nuevo.

| Campo | Regla |
|---|---|
| Nombre | 3 a 100 caracteres; letras, espacios, apóstrofes y guiones |
| Documento | 3 a 15 dígitos |
| Teléfono | 10 dígitos |
| Correo | usuario@correo.com |
| Dirección | Opcional; 5 a 200 caracteres |
| Fecha de radicación | AAAA-MM-DD HH:MM, no futura; Enter usa la actual |
| Asunto | 5 a 150 caracteres |
| Descripción | 20 a 2000 caracteres, en una sola línea |

Al terminar se muestra el radicado y se guarda en `data/`. Cada registro ocupa una línea del archivo, con los campos separados por `|`; por eso ese símbolo se reemplaza por `/` si aparece en la descripción.

## 2. Consultar PQRS
Lista las solicitudes activas. Permite ver el radicado indicando tipo y número, también de las solucionadas.

## 3. Registrar cambio en PQRS
Indicar tipo y número y confirmar. El orden es Registrada, En proceso, Solucionada.

## 4. Estadísticas
Muestra los indicadores y los exporta a `data/Reporte.txt`. Las PQRS activas con 5 días o menos para vencer, o ya vencidas, aparecen en la estadística 4.

## 5. Salir
Cierra el programa.
