#!/usr/bin/env python3
"""Gestiona la lista de correos autorizados (guardada solo como hashes).

Uso:
  python3 tools/acceso.py alta   correo@ejemplo.com   # autoriza
  python3 tools/acceso.py baja   correo@ejemplo.com   # revoca
  python3 tools/acceso.py hash   correo@ejemplo.com   # muestra el hash sin tocar la lista
  python3 tools/acceso.py listar                      # cuantos hashes hay

Despues de alta/baja: git add usuarios.json && git commit && git push
La app lee usuarios.json en cada consulta (cache de 24 h en el reloj).
"""
import hashlib
import json
import os
import sys

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FICHERO = os.path.join(RAIZ, "usuarios.json")


def normalizar(correo: str) -> str:
    # Igual que LluAccess.normalize en la app: sin espacios de los extremos, en minusculas.
    return correo.strip(" ").lower()


def hash_correo(sal: str, correo: str) -> str:
    return hashlib.sha256((sal + normalizar(correo)).encode("utf-8")).hexdigest()


def cargar() -> dict:
    with open(FICHERO, encoding="utf-8") as f:
        return json.load(f)


def guardar(datos: dict) -> None:
    datos["hashes"] = sorted(set(datos["hashes"]))
    with open(FICHERO, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)
        f.write("\n")


def main(argv: list) -> int:
    if len(argv) < 2 or argv[1] not in ("alta", "baja", "hash", "listar"):
        print(__doc__)
        return 1
    orden = argv[1]
    datos = cargar()
    if orden == "listar":
        print(len(datos["hashes"]), "correos autorizados")
        return 0
    if len(argv) < 3 or "@" not in argv[2]:
        print("Falta el correo.")
        return 1
    correo = argv[2]
    h = hash_correo(datos["sal"], correo)
    if orden == "hash":
        print(h)
    elif orden == "alta":
        datos["hashes"].append(h)
        guardar(datos)
        print("Alta:", normalizar(correo))
    elif orden == "baja":
        if h not in datos["hashes"]:
            print("No estaba autorizado:", normalizar(correo))
            return 1
        datos["hashes"] = [x for x in datos["hashes"] if x != h]
        guardar(datos)
        print("Baja:", normalizar(correo))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
