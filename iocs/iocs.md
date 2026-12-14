# Indicadores de compromiso (IOC)

## Dominios y hostnames

| Valor | Tipo | Contexto |
| :--- | :--- | :--- |
| `grupogoodwill[.]com` | Dominio | Dominio del remitente (From) |
| `forojugador[.]com` | Dominio | Dominio del Reply-To |
| `10.196.252.46.host.secureserver[.]net` | Hostname | Hostname del enlace del PDF y del LNK. Resuelve a `46.252.196.10` |
| `notificacion.takbmaadm[.]shop` | Dominio | Destino de la redirección desde `/pdf/` |
| `ept.tmsja[.]pics` | Dominio | Relacionado en el informe de Triage |
| `ntfisca[.]com` | Dominio | Relacionado en el informe de Triage |
| `agrobrast[.]com` | Dominio | Relacionado en el informe de Triage |
| `atanotificacion[.]com` | Dominio | Relacionado en el informe de Triage |
| `mail.atanotificacion[.]com` | Hostname | Subdominio de correo relacionado |
| `configat.dadjugs[.]cfd` | Hostname | Relacionado en el informe de Triage |

## Direcciones de correo

| Valor | Tipo | Contexto |
| :--- | :--- | :--- |
| `proveedores@grupogoodwill[.]com` | Email | Remitente (From) |
| `notificacionjudicial@forojugador[.]com` | Email | Dirección de respuesta (Reply-To) |

## Direcciones IP

| Valor | Tipo | Contexto |
| :--- | :--- | :--- |
| `46[.]252[.]196[.]10` | IP | Resolución DNS del hostname intermedio. Rango GoDaddy, ASN AS20773 |
| `73[.]161[.]133[.]176` | IP | Observada en las cabeceras del correo |
| `172[.]67[.]140[.]206` | IP | Cloudflare, asociada al segundo dominio. Infraestructura compartida |
| `104[.]21[.]9[.]6` | IP | Cloudflare, asociada al segundo dominio. Infraestructura compartida |

## URLs y rutas

| Valor | Tipo | Contexto |
| :--- | :--- | :--- |
| `hxxps://10.196.252.46.host.secureserver[.]net/pdf/?validaruser=[correo]` | URL | Enlace de la anotación `/Link` del PDF. El correo del destinatario está omitido |
| `/pdf/` | Ruta | Redirige por JavaScript a `notificacion.takbmaadm[.]shop` |
| `/check.php` | Ruta | Recibe datos de la pantalla de verificación y responde con estado JSON |
| `/vendas.html` | Ruta | Página "Desktop Access" para visitantes rechazados |
| `/0053991f-7ce0-473e-b2d5-2dda7ca7878e/de1227f1-6faf-4c47-8c1a-b8a03a701713` | Ruta | URL reconstruida por el LNK |
| `/0053991f-7ce0-473e-b2d5-2dda7ca7878e/de1227f1-6faf-4c47-8c1a-b8a03a701713.html` | Ruta | Segundo documento HTML de la cadena |
| `/g1/ld1/` | Ruta | Recurso solicitado como `text/vbscript` |

## Hashes

| Valor | Tipo | Archivo |
| :--- | :--- | :--- |
| `fc4442483b90101a6c8324129a0e8e912b8ff2e659ce9eeead486be6ebb2655b` | SHA-256 | `.eml` original |
| `34c2a8624c99f7776a3d1bb0bc656b00d0a4523b6a7dec1f703e2600a6ec39fa` | SHA-256 | ZIP obtenido en la investigación |
| `502611a145bd0595ff78e4c28a6fe649679b6c71aadbc69b603cd868875dcbe4` | SHA-256 | Acceso directo LNK del ZIP. Coincide con Hybrid Analysis |

## Credenciales y metadatos del adjunto

| Valor | Tipo | Contexto |
| :--- | :--- | :--- |
| `2119` | Contraseña del PDF | Indicada en el cuerpo del correo. No era necesaria para abrirlo (`User password` vacía) |
| `Documento bad7381ad4444874a0a4bbc8e453b62b` | Metadato | Título del PDF |
| `Webmail IMAP Extractor Newsletter 6.18` | Cabecera | X-Mailer del correo. Falsificable, útil solo junto a otros indicadores |

## Informes de terceros

| Referencia | Tipo | Contexto |
| :--- | :--- | :--- |
| Triage `261117-g5224sy17n` | Sandbox | Relaciona una muestra ZIP/LNK con el hostname intermedio |
| Hybrid Analysis (SHA-256 del LNK) | Sandbox | Registra `mshta.exe` con la misma URL reconstruida |
