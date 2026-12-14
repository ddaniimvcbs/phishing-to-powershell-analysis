# Análisis del PDF y su contenido

El atacante mencionaba la contraseña del pdf en el propio cuerpo del correo, pero para asegurarme decidí lanzar `qpdf --show-encryption`


![Imagen comando qpdf --show-encryption](../capturas/03-2-Informacion-con-qpdf.png)

El atacante indica en el cuerpo del correo la contraseña `2119` para abrir el PDF. Para comprobarlo, se ejecutó `qpdf --show-encryption`, que muestra que el documento tiene cifrado pero sin contraseña de usuario (`User password =` vacío). Es decir, el PDF se abre sin necesidad de ninguna clave.





Con el comando `pdfimages -all` para sacar una copia de la imagen previa del pdf:

![Imagen del pdf](../capturas/imagen-pdf.png)

- La imagen muestra la página del PDF descifrado. Simula una citación judicial electrónica del Ministerio de Justicia, con logotipo, tabla de expediente, fecha de audiencia y un botón "Consultar la citación". La anotación del enlace cubre la página, incluido el área del botón. El texto cita el "artículo 98.1 del Código de Procedimiento Civil", que no existe en España (la norma es la Ley de Enjuiciamiento Civil), y los teléfonos del pie no se han verificado.



## Contenido oculto del PDF.

A continuación se lanza el comando `qpdf --json archivo.pdf | grep -iE '/URI|/Rect|/Link|/OpenAction|/AA|/JS|/JavaScript|/Launch|/EmbeddedFile' -C 3`, en busca de:

- URLs incrustadas.

- Zonas rectangulares (se suelen ocultar muchisimas cosas con esto en los PDFs)

- JavaScript.

- Acciones que se ejecuten al abrir el documento o pasar el ratón por algún lugar.

- Archivos incrustados.

- Etcétera.

![Imagen informacion en json de qpdf del pdf](../capturas/03-Informacion-con-qpdf(2).png)


- El PDF contiene un enlace oculto: una anotación `/Link` cuyo rectángulo (`/Rect`) ocupa casi toda la página, con el borde desactivado (`/Border [0 0 0]`). Por la estructura del objeto, cualquier clic en el documento debería activar la URL, aunque no se ha comprobado abriendo el archivo.

- El enlace apunta a un hostname cuya parte final contiene una IP privada (`10.196.252.46`). Sin embargo, `dig` muestra que el hostname resuelve a la IP pública `46.252.196.10`. 

![Imagen IP inversa](../capturas/04-captura-dig.png)



## WhoIs?
El whois de esa IP la asigna a GoDaddy.

![Imagen resultado whois de la ip privada](../capturas/04-captura-whois.png)
