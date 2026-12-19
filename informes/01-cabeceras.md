# Análisis de las cabeceras

Las cabeceras se han extraído del archivo .eml original.

> SHA-256 del '.eml': 'fc4442483b90101a6c8324129a0e8e912b8ff2e659ce9eeead486be6ebb2655b'


## Resultado de la extracción de las cabeceras

| Cabecera | Valor                                                                 |
| :------------------- | :-------------------------------------------------------- |
| From                 | `proveedores@grupogoodwill[.]com`                         |
| Reply-to             | `notificacionjudicial@forojugador[.]com`                  |
|Subject               | `Envío de Citación Judicial Nº0745 - Documento Adjunto`   |
|Date                  |  19/11/2026 03:14 UTC                                     |
| X-Mailer             | `Webmail IMAP Extractor Newsletter 6.18`                  |
|Authentication-Results| SPF=pass DKIM=pass DMARC=pass (p=NONE)                    |


![Cabeceras del correo](../capturas/01-cabeceras.png)


Teniendo esta información, las anomalías en las cabeceras son las siguientes.

### Anomalías detectadas: 

1.  El dominio del From (`grupogoodwill[.]com`) no coincide con el del Reply-To (`forojugador[.]com`). Por sí solo no basta para considerarlo malicioso, pero aquí se suma a los demás indicios.

2.  El asunto presenta una urgencia (como en este caso, una citación judicial) para que la victima preste atención máxima al correo y lo que pudiera contener.

3.  La cabecera X-Mailer declara Webmail IMAP Extractor Newsletter 6.18, un software que no tiene nada que ver con un servicio de correo judicial.

4. El adjunto es un PDF cifrado, lo que impide a los filtros antivirus y de correo analizar su contenido. Se comprobó usando `qpdf --show-encryption`.

Un From y un Reply-To con dominios distintos no es, por sí solo, un indicador de fraude: muchas organizaciones usan servicios externos para gestionar las respuestas. En este caso se combinan con otros indicios (asunto de urgencia, PDF cifrado y X-Mailer inusual), por lo que se considera una anomalía que merece revisión.

El correo supera las validaciones del dominio que aparece en el From, por lo que las cabeceras por sí solas no permiten saber si el envío fue legítimo. Para determinarlo haría falta información externa al .eml, como el registro del dominio o el acceso a la cuenta de envío.

El cuerpo del correo, el pdf y los contenidos ocultos de este último, continúan en [02-cuerpo-y-enlances.md](02-cuerpo-y-enlances.md.md)
