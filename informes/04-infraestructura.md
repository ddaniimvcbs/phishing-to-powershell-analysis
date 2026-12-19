# Análisis de la infraestructura

El punto de partida de este análisis es el hostname del enlace del PDF (`10[.]196[.]252[.]46[.]host[.]secureserver[.]net`). Al analizarlo se encontraron rutas adicionales por casualidad, como la ruta `/pdf/` que se explica más adelante en este informe. También se podría haber hecho un reconocimiento o una enumeración de directorios, pero eso levanta sospechas y pasaría a ser un análisis más activo.


Cabe mencionar que el equipo desde el que se hacen todas las pruebas tiene como sistema operativo una distribución de Linux.


## WhoIs
La IP asociada al hostname figura en el WhoIs a nombre de GoDaddy, con ASN `AS21499`.


![Imagen resultado whois de la IP](../capturas/04-captura-whois.png)


- El rango pertenece a Host Europe GmbH (GoDaddy) y es `46.252.192.0/20`.
- El contacto de abuso es `abuse@godaddy.com`.
- El hostname inverso (PTR) es `10.196.252.46.host.secureserver.net`. Contiene la IP al revés, lo que es un patrón habitual en hosting compartido. De ahí sale el enlace del PDF. Como `10.196.252.46` pertenece al rango privado `10.0.0.0/8`, parece una IP interna; al invertirla se obtiene `46.252.196.10`, que es pública.
- Esta información está verificada a fecha de 2026-11-06.


## Escaneo en urlscan.io con User-Agent Linux

Se envió a urlscan.io la raíz del host (`http://10.196.252.46.host.secureserver.net/`) con un User-Agent de Linux. Los resultados fueron:


![Captura pantalla resultado urlscan.io con user-agent Linux](../capturas/05-captura-urlscan.io-useragentlinux.png)


1. La página hace peticiones a dos IP de Google: `142[.]251[.]20[.]95`, que corresponde a `fonts.googleapis.com` (hojas de estilo de Google Fonts), y `142[.]251[.]20[.]94`, que corresponde a `fonts.gstatic.com` (archivos de fuente). Son servicios legítimos que la página usa para mostrar tipografías.


2. La última página que carga es `vendas.html`.


![Captura pantalla preview de la pág](../capturas/06-captura-urlscan.io-previewpag.png)


3. La vista previa muestra que el contenido solo está disponible desde un ordenador de escritorio. Las peticiones HTTP muestran una llamada a `check.php` que responde antes de cargar `vendas.html`. Esto hace sospechar que el sitio filtra a los visitantes según el entorno, aunque el escaneo no muestra el criterio exacto que usa el servidor (ver a continuación):


![Captura pantalla peticiones http de la pág](../capturas/07-captura-peticioneshttp.png)


4. Al escanear la raíz sin el parámetro `validaruser`, la página pasa por `check.php` y termina en `vendas.html`, dentro del mismo host. La captura no permite saber si el factor decisivo fue el User-Agent, la ausencia del parámetro o ambos.


Para comprobar esto último, se intenta cargar el recurso `check.php`con urlscan.io:

![Captura pantalla cargar check.php](../capturas/resultado_cargar_check.png)

El servidor responde {"status":"bad","reason":"BAD_METHOD"}. Esto no permite saber si el User-Agent influye: check.php solo acepta POST y rechaza la petición antes de revisar cualquier otro dato. Para comprobarlo habría que repetir el POST que hace la página. No se ha hecho, para no interactuar con el servidor de forma activa.

El comportamiento de la ruta `/pdf/` y de la página de verificación, así como las respuestas de `check.php`, se describen en [05-cadena-web.md](05-cadena-web.md).
