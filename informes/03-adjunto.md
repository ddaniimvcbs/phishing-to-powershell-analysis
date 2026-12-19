# Análisis del PDF y su contenido

El atacante mencionaba la contraseña del pdf en el propio cuerpo del correo, pero para asegurarme decidí lanzar `pdfinfo`:

![Resultado de pdfinfo con la contraseña 2119](../capturas/03-pdfinfo-upw.png)

El atacante indica en el cuerpo del correo la contraseña `2119` para abrir el PDF. Para comprobarlo se ejecutó `pdfinfo` (ver arriba) sobre el archivo: sin contraseña devuelve `Incorrect password`, y con `-upw 2119` muestra los metadatos y confirma que el documento está cifrado con RC4. Es decir, el PDF necesita esa clave para abrirse, y el correo la facilita para que la víctima pueda hacerlo.

Para trabajar con las imágenes, se creó una copia descifrada con `qpdf --decrypt`, sin tocar el original. Después se extrajeron las imágenes con `pdfimages -all`:

![Imagen extraída del PDF con pdfimages](../capturas/imagen-pdf.png)

- La imagen muestra la página del PDF descifrado. Simula una citación judicial electrónica del Ministerio de Justicia, con logotipo, tabla de expediente, fecha de audiencia y un botón "Consultar la citación". La anotación del enlace cubre la página, incluido el área del botón. El texto cita el "artículo 98.1 del Código de Procedimiento Civil", que no existe en España (la norma es la Ley de Enjuiciamiento Civil), y los teléfonos del pie no se han verificado.

## Contenido oculto del PDF

Sobre la copia descifrada `descifrado.pdf` se lanza el comando `qpdf --json descifrado.pdf | grep -iE '/URI|/Rect|/Link|/OpenAction|/AA|/JS|/JavaScript|/Launch|/EmbeddedFile' -C 3`, en busca de:

- URLs incrustadas.
- Zonas rectangulares (se suelen ocultar muchas cosas con esto en los PDFs).
- JavaScript.
- Acciones que se ejecuten al abrir el documento o pasar el ratón por algún lugar.
- Archivos incrustados.
- Etcétera.

![Resultado de qpdf --json filtrado con grep](../capturas/03-Informacion-con-qpdf(2).png)

- El PDF contiene un enlace oculto: una anotación `/Link` cuyo rectángulo (`/Rect`) ocupa casi toda la página, con el borde desactivado (`/Border [0 0 0]`). Por la estructura del objeto, cualquier clic en el documento debería activar la URL, aunque no se ha comprobado abriendo el archivo.

- El enlace apunta a un hostname cuya parte final contiene una IP privada (`10.196.252.46`). Sin embargo, `dig` muestra que el hostname resuelve a la IP pública `46.252.196.10`. El análisis de esa infraestructura está en `04-infraestructura.md`.

![Resultado de dig sobre el hostname](../capturas/04-captura-dig.png)


La anterior infraestructura se analiza en el siguiente archivo [04-infraestructura.md](04-infraestructura.md)
