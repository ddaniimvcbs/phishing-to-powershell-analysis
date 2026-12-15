# Indicadores de compromiso (IOC)

**Estado a la fecha de revisión:** [completar: activo / inactivo, con fecha]
 
## Cómo leer el riesgo
 
- **Alto:** bloquear o vigilar cuanto antes. Es infraestructura del ataque o un indicador exacto.
- **Medio:** útil para detección, pero conviene confirmarlo antes de bloquear.
- **Bajo:** solo contexto. No bloquear por sí solo, porque puede afectar a terceros o ser fácil de falsificar.
 
## Dominios y nombres de host
 
| Valor | Tipo | Riesgo | Contexto |
|---|---|---|---|
| grupogoodwill[.]com | Dominio | Alto | Dominio legítimo usado para suplantar al remitente. No es infraestructura del atacante: la empresa es víctima |
| forojugador[.]com | Dominio | Alto | Dominio de la dirección de respuesta (Reply-To). Dominio legítimo usado sin permiso |
| 10.196.252.46.host.secureserver[.]net | Nombre de host | Alto | Host del enlace del PDF y del LNK. Apunta a 46.252.196.10 |
| notificacion.takbmaadm[.]shop | Dominio | Alto | Destino de la redirección de `/pdf/` |
| ept.tmsja[.]pics | Dominio | Medio | Relacionado en el informe de Triage. No aparece directamente en el correo |
| ntfisca[.]com | Dominio | Medio | Relacionado en el informe de Triage. No aparece directamente en el correo |
| agrobrast[.]com | Dominio | Medio | Relacionado en el informe de Triage. No aparece directamente en el correo |
| atanotificacion[.]com | Dominio | Medio | Relacionado en el informe de Triage. No aparece directamente en el correo |
| mail.atanotificacion[.]com | Nombre de host | Medio | Subdominio de correo relacionado con el anterior |
| configat.dadjugs[.]cfd | Nombre de host | Medio | Relacionado en el informe de Triage. No aparece directamente en el correo |
 
## Direcciones de correo
 
| Valor | Tipo | Riesgo | Contexto |
|---|---|---|---|
| proveedores@grupogoodwill[.]com | Correo | Medio | Remitente (From). Puede falsificarse, así que bloquearla tiene poco efecto |
| notificacionjudicial@forojugador[.]com | Correo | Medio | Dirección de respuesta (Reply-To). Igual que la anterior, es fácil de cambiar |
 
## Direcciones IP
 
| Valor | Tipo | Riesgo | Contexto |
|---|---|---|---|
| 46[.]252[.]196[.]10 | IP | Alto | A esta IP resuelve el host intermedio. Pertenece a GoDaddy (ASN AS20773) |
| 73[.]161[.]133[.]176 | IP | Bajo-medio | Aparece en las cabeceras del correo. Probablemente es un equipo comprometido usado como relé, no infraestructura del atacante. Úsala como indicio, no la bloquees sin revisar antes |
| 172[.]67[.]140[.]206 | IP | Bajo | Cloudflare, ligada al segundo dominio. Infraestructura compartida: bloquearla afecta a miles de sitios legítimos |
| 104[.]21[.]9[.]6 | IP | Bajo | Cloudflare, ligada al segundo dominio. Infraestructura compartida: bloquearla afecta a miles de sitios legítimos |
 
## URLs y rutas
 
| Valor | Tipo | Riesgo | Contexto |
|---|---|---|---|
| hxxps://10.196.252.46.host.secureserver[.]net/pdf/?validaruser=[correo] | URL | Alto | Enlace de la anotación /Link del PDF. El correo del destinatario va omitido |
| /0053991f-7ce0-473e-b2d5-2dda7ca7878e/de1227f1-6faf-4c47-8c1a-b8a03a701713 | Ruta | Alto | URL que reconstruye el LNK |
| /0053991f-7ce0-473e-b2d5-2dda7ca7878e/de1227f1-6faf-4c47-8c1a-b8a03a701713.html | Ruta | Alto | Segundo documento HTML de la cadena |
| /pdf/ | Ruta | Medio | Redirige con JavaScript a notificacion.takbmaadm[.]shop. Es una ruta genérica, así que solo sirve junto con el dominio |
| /g1/ld1/ | Ruta | Medio | Recurso que se pide como text/vbscript |
| /check.php | Ruta | Bajo | Recibe los datos de la pantalla de verificación y responde con un estado en JSON. Nombre común en muchas webs |
| /vendas.html | Ruta | Bajo | Página "Desktop Access" para visitantes rechazados. Nombre genérico |
 
## Hashes
 
| Valor | Tipo | Riesgo | Archivo |
|---|---|---|---|
| fc4442483b90101a6c8324129a0e8e912b8ff2e659ce9eeead486be6ebb2655b | SHA-256 | Alto | .eml original |
| 34c2a8624c99f7776a3d1bb0bc656b00d0a4523b6a7dec1f703e2600a6ec39fa | SHA-256 | Alto | ZIP obtenido en la investigación |
| 502611a145bd0595ff78e4c28a6fe649679b6c71aadbc69b603cd868875dcbe4 | SHA-256 | Alto | Acceso directo LNK del ZIP. Coincide con Hybrid Analysis |
 
## Credenciales y metadatos del adjunto
 
| Valor | Tipo | Riesgo | Contexto |
|---|---|---|---|
| 2119 | Contraseña del PDF | Bajo | Viene indicada en el cuerpo del correo. No hace falta para abrirlo (la contraseña de usuario está vacía). Es la clave de la muestra, no una credencial real |
| bad7381ad4444874a0a4bbc8e453b62b | Metadato | Bajo | Título del PDF |
| Webmail IMAP Extractor Newsletter 6.18 | Cabecera | Bajo | X-Mailer del correo. Se puede falsificar, así que solo sirve junto con otros indicadores |
 
## Informes de terceros
 
| Referencia | Tipo | Contexto |
|---|---|---|
| Triage 261117-g5224sy17n | Sandbox | Relaciona una muestra ZIP/LNK con el host intermedio |
| Hybrid Analysis (SHA-256 del LNK) | Sandbox | Registra mshta.exe con la misma URL reconstruida |
