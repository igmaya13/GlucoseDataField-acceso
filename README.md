# Acceso a la app Glucosa (lista de usuarios)

Este repo es **público** a propósito: la app lo lee sin credenciales.
Por eso **nunca guarda correos**, solo hashes SHA-256 con sal:

    hash = sha256(sal + correo_en_minusculas_sin_espacios)

La sal está en `usuarios.json`. Un hash no permite recuperar el correo de forma directa,
aunque quien conozca un correo puede comprobar si está en la lista.

## Dar de alta o de baja

    python3 tools/acceso.py alta  persona@ejemplo.com
    python3 tools/acceso.py baja  persona@ejemplo.com
    python3 tools/acceso.py listar

Luego:

    git add usuarios.json
    git commit -m "Alta de usuario"
    git push

## Cómo lo usa la app

- Al consultar, la app pide `usuarios.json` y calcula el hash del correo de LibreLinkUp
  introducido en los ajustes.
- Si el hash está en la lista, muestra la glucosa. Si no, muestra
  «Sin acceso. Contacta con el admin».
- Si la app ya comprobó el acceso en las últimas 24 h, no vuelve a pedir la lista.
- Si GitHub no responde, un acceso concedido en los últimos 7 días sigue funcionando.

**Límite:** esto impide el uso normal, no un uso decidido. Quien pueda modificar la app
puede saltarse la comprobación. Para control real hace falta un backend propio.
