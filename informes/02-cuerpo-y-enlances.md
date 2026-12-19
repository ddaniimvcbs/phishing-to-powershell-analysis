# Análisis cuerpo del correo

![Imagen contenido del correo abierto en Gmail](../capturas/02-imagen-contenido-correo.png)

El cuerpo es muy breve y no contiene datos verificables sobre el procedimiento:

- Saludo genérico ("Estimado/a Sr./Sra.") sin nombre del destinatario ni número de expediente.

- Firma atribuida a un "Asistente de Juez" del "Tribunal de Justicia de Madrid", sin datos de contacto ni referencia al órgano.

- Una única frase de notificación: "Notificación en adjunto".

- La contraseña del PDF aparece en el propio cuerpo: `2119`. Así, el adjunto cifrado y la clave viajan en el mismo mensaje.

Gmail clasifica el correo como spam y advierte de que contiene un adjunto cifrado que no puede analizar. El mensaje también presiona para abrir el archivo de inmediato, algo que se usa habitualmente para generar urgencia.

El PDF adjunto y su contenido se analizan en [03-adjunto.md](03-adjunto.md)
