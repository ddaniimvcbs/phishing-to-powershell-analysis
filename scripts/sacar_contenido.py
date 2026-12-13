from email import policy                # Para aplicar política que usará el parser
from email.parser import BytesParser    # Para sacar el correo en bytes crudos
from pathlib import Path                # Librería para interactuar con paths
import sys                              # Para salir del programa si algo falla

CAMPOS = ["From", "Reply-To", "Subject", "Date", "X-Mailer", "Authentication-Results"]

archivo_correo = Path("correo_sospechoso.eml")


if not archivo_correo.exists():

    print(f"Error: no existe el archivo '{archivo_correo}'.")

    sys.exit(1)


if archivo_correo.suffix.lower() != ".eml":

    print("Aviso: el archivo no tiene extensión .eml, se intentará leer igualmente.")

# Leer y parsear
try:

    with archivo_correo.open("rb") as archivo:

        mensaje = BytesParser(policy=policy.default).parse(archivo)


except PermissionError:

    print("Error: no tienes permiso para leer el archivo.")

    sys.exit(1)


except Exception as error:

    print(f"Error al parsear el correo: {error}")

    sys.exit(1)


if not mensaje.keys():

    print("El archivo no parece contener cabeceras de correo.")

    sys.exit(1)


for campo in CAMPOS:

    valor = mensaje.get(campo)

    if valor is None:

        print(f"{campo}: (no encontrado)")

    else:

        print(f"{campo}: {valor}")

for parte in mensaje.walk():

    if parte.is_multipart():

        continue

    nombre = parte.get_filename()

    print(parte.get_content_type(), nombre or "(sin nombre)")
