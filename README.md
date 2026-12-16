# Análisis de un correo de phishing: metodología y cadena de ataque

> **Estado:** repositorio en desarrollo. El análisis de la cadena de ataque y de la infraestructura está completo en lo que respecta a los artefactos conservados. Algunas etapas, como el contenido de la última carga (`/g1/ld1/`), no se han podido recuperar y se indican como pendientes.

En este repositorio se analiza un correo que **se hace pasar por un Tribunal de Instancia de Madrid, España**. El caso se ha notificado a **INCIBE** y a diversas plataformas.

El objetivo es que cualquiera que lea este repositorio sepa:
- qué elementos maliciosos puede contener un correo,
- si el dominio que aparece como remitente es legítimo o está siendo usado sin su consentimiento,
- qué metodologías emplean los atacantes en cada etapa.

## Cadena de ataque

1. El correo simula una citación judicial y adjunta un PDF protegido con contraseña, que el propio mensaje facilita.
2. El PDF contiene un enlace que ocupa casi toda la página, así que cualquier clic en el documento lo abre.
3. El enlace lleva a un dominio intermedio que comprueba el navegador y el dispositivo antes de continuar.
4. Quien supera esa comprobación recibe un ZIP con un acceso directo de Windows (`.lnk`) que apunta a `powershell.exe`.
5. Al ejecutarse, lanza PowerShell minimizado, reconstruye una URL a partir de cadenas Base64 y ejecuta `mshta.exe` con ella.
6. Esa URL carga HTML y JavaScript que intenta mover la ventana fuera del área visible y solicita una segunda etapa como VBScript.
7. Según el sandbox de Hybrid Analysis, la muestra analizada registra descargas por PowerShell, manipulación de procesos y posible persistencia.

## Herramientas utilizadas

Estas son las herramientas empleadas en el análisis y su uso concreto:

- `qpdf`: para descifrar y comprobar la estructura del PDF.
- `pdfinfo`: para consultar información y metadatos del PDF.
- `pdftotext`: para extraer el texto del PDF.
- `tesseract`: para reconocer el texto que estaba dentro de las imágenes.
- `dig`: para consultar la resolución DNS del dominio.
- `whois`: para consultar información sobre la IP y el ASN.
- `urlscan.io`: para revisar las peticiones asociadas a la página, con un User-Agent de Linux.
- `Hybrid Analysis`: para analizar en sandbox el acceso directo (`.lnk`) y consultar el comportamiento registrado.

## Estructura del repositorio

- `informe/`: análisis detallado por secciones.
- `iocs/`: indicadores de compromiso, con su nivel de riesgo.
- `muestras/`: artefactos del caso, protegidos con contraseña.
- `scripts/`: scripts utilizados durante el análisis.
- `capturas/`: capturas de pantalla citadas en los informes.

## Aviso sobre las muestras

Las muestras están protegidas con contraseña (`infected`) y no deben ejecutarse en un equipo de uso habitual. Los dominios y URLs aparecen defangeados (`hxxps://`, `[.]`) para evitar accesos accidentales.

## Uso responsable

Este material tiene fines educativos y de concienciación. Las pruebas activas sobre la infraestructura deben hacerse solo desde entornos aislados y con autorización.
