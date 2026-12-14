# Análisis de un correo de phishing: metodología y cadena de ataque

En este repositorio, se analizará un correo que **se hace pasar por un Tribunal de Instancia en Madrid, España.** El reporte se ha notificado a **INCIBE** y diversas plataformas. Me encargaré de que cualquiera que termine de leer este repo, sepa **qué elementos maliciosos puede contener un correo,** si el dominio del cual nos llega el correo es legítimo, o  puede estar  siendo usado sin su consentimiento, y diferentes metodologías de los atacantes.

## Cadena de ataque

1. El correo simula una citación judicial y adjunta un PDF protegido con contraseña, que el propio mensaje facilita.
2. El PDF contiene un enlace que ocupa casi toda la página, así que cualquier clic en el documento lo abre.
3. El enlace lleva a un dominio intermedio que comprueba el navegador y el dispositivo antes de continuar.
4. Quien supera esa comprobación recibe un ZIP con un acceso directo de Windows (.lnk) que apunta a `powershell.exe`.
5. Al ejecutarse, lanza PowerShell minimizado, reconstruye una URL a partir de cadenas Base64 y ejecuta `mshta.exe` con ella.
6. Esa URL carga HTML y JavaScript que intenta mover la ventana fuera del área visible y solicita una segunda etapa como VBScript.
7. Según el sandbox de Hybrid Analysis, la muestra analizada registra descargas por PowerShell, manipulación de procesos y posible persistencia.

## Herramientas usadas

Este es el conjunto de herramientas usadas para todos los analisis, y la descripción exacta de que uso exacto se le ha dado.

- `qpdf`: para descifrar y comprobar la estructura del PDF.
- `pdfinfo`: para consultar información y metadatos del PDF.
- `pdftotext`: para extraer el texto del PDF.
- `pdfimages`: para extraer las imágenes del PDF.
- `ImageMagick identify`: para consultar las características de las imágenes.
- `tesseract`: para reconocer el texto que estaba dentro de las imágenes.
- `dig`: para consultar la resolución DNS del dominio.
- `whois`: para consultar información sobre la IP y el ASN.
- `urlscan.io`: para revisar las peticiones que aparecen asociadas a la página.
- `Hybrid Analysis`: para ejecutar el enlance directo que apunta a `powershell.exe` (sandboxing).
