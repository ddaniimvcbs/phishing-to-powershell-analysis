# Análisis del PDF y su contenido

El atacante mencionaba la contraseña del pdf en el propio cuerpo del correo, pero para asegurarme decidí lanzar `qpdf --show-encryption`


![Imagen comando qpdf --show-encryption](../capturas/03-2-Informacion-con-qpdf.png)

El atacante indica en el cuerpo del correo la contraseña `2119` para abrir el PDF. Para comprobarlo, se ejecutó `qpdf --show-encryption`, que muestra que el documento tiene cifrado pero sin contraseña de usuario (`User password =` vacío). Es decir, el PDF se abre sin necesidad de ninguna clave.


A continuación se lanza el comando `qpdf --json archivo.pdf | grep -iE '/URI|/Rect|/Link|/OpenAction|/AA|/JS|/JavaScript|/Launch|/EmbeddedFile' -C 3`, en busca de:

- URLs incrustadas.

- Zonas rectangulares (se suelen ocultar muchisimas cosas con esto en los PDFs)

- JavaScript.

- Acciones que se ejecuten al abrir el documento o pasar el ratón por algún lugar.

- Archivos incrustados.

- Etcétera.


![Imagen informacion en json de qpdf del pdf](../capturas/03-Informacion-con-qpdf(2).png)
