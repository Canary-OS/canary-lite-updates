#!/usr/bin/env python3
"""Verifica que un manifiesto de CanaryOS Lite es válido.

Uso: python3 scripts/verificar-manifiesto.py [manifiesto.json] [--version-actual 0.5]
Comprueba los campos que usa el sistema (canaryos-update-check y
canaryos-apply-update de la 0.5): version, paquete_url y sha256.
"""
import json, re, sys


def vtuple(v):
    return tuple(int(p) if p.isdigit() else 0
                 for p in str(v).replace("-", ".").split("."))


def main():
    ruta = "manifiesto.json"
    actual = None
    args = sys.argv[1:]
    while args:
        a = args.pop(0)
        if a == "--version-actual":
            actual = args.pop(0)
        else:
            ruta = a
    try:
        man = json.load(open(ruta, encoding="utf-8"))
    except Exception as e:
        sys.exit(f"ERROR: {ruta} no es JSON válido: {e}")

    errores = []
    version = str(man.get("version", ""))
    if not re.fullmatch(r"\d+(\.\d+)*", version):
        errores.append(f"version no válida: {version!r} (ej. 0.7)")
    url = man.get("paquete_url", "")
    if not (isinstance(url, str) and url.startswith("https://") and url.endswith(".tar.gz")):
        errores.append(f"paquete_url debe ser https y acabar en .tar.gz: {url!r}")
    if "Canary-OS" in str(url):
        errores.append("paquete_url aún lleva el marcador Canary-OS: pon el usuario real de GitHub")
    sha = str(man.get("sha256", ""))
    if not re.fullmatch(r"[0-9a-fA-F]{64}", sha):
        errores.append("sha256 debe tener 64 caracteres hexadecimales")
    elif set(sha) == {"0"}:
        errores.append("sha256 es todo ceros (marcador): genera el paquete con generar-actualizacion.py")
    if "reinicio" in man and not isinstance(man["reinicio"], bool):
        errores.append("reinicio debe ser true o false")

    if errores:
        for e in errores:
            print("ERROR:", e)
        sys.exit(1)
    print(f"OK: manifiesto válido — CanaryOS Lite {version}")
    print(f"    paquete: {url}")
    print(f"    sha256:  {sha.lower()}")
    if actual:
        if vtuple(version) > vtuple(actual):
            print(f"    Un sistema en {actual} vería el aviso de actualización a {version}.")
        else:
            print(f"    Un sistema en {actual} NO vería aviso (la versión no es mayor).")


if __name__ == "__main__":
    main()
