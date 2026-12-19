#!/usr/bin/env python3
"""Genera un paquete de actualización de CanaryOS Lite y su manifiesto.

Uso:
  python3 scripts/generar-actualizacion.py \
      --version 0.7 \
      --overlay /ruta/al/overlay07 \
      --usuario TU_Canary-OS_GITHUB \
      --notas "Qué trae esta versión" \
      [--repo canaryos-lite-updates] [--reinicio] [--salida dist]

El overlay es una carpeta con los archivos a sustituir, con rutas
desde la raíz del sistema (ej.: usr/local/bin/canaryos-update).
Crea en la carpeta de salida:
  canaryos-<version>.tar.gz   paquete para adjuntar a la Release
  canaryos-<version>.tar.gz.sha256
  manifiesto.json             para sustituir el de la raíz del repo
"""
import argparse, hashlib, json, os, sys, tarfile, time


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--version", required=True, help="Versión nueva, ej. 0.7")
    ap.add_argument("--overlay", required=True, help="Carpeta con los archivos (rutas desde /)")
    ap.add_argument("--usuario", required=True, help="Usuario de GitHub dueño del repo")
    ap.add_argument("--repo", default="canaryos-lite-updates")
    ap.add_argument("--notas", default="", help="Notas de la versión en español")
    ap.add_argument("--fecha", default=time.strftime("%Y-%m-%d"))
    ap.add_argument("--reinicio", action="store_true", help="Pedir reinicio tras actualizar")
    ap.add_argument("--salida", default="dist")
    args = ap.parse_args()

    if not os.path.isdir(args.overlay):
        sys.exit(f"ERROR: no existe la carpeta overlay {args.overlay}")
    archivos = []
    for raiz, _dirs, nombres in os.walk(args.overlay):
        for n in nombres:
            archivos.append(os.path.relpath(os.path.join(raiz, n), args.overlay))
    if not archivos:
        sys.exit("ERROR: el overlay está vacío, no hay nada que empaquetar")
    # El paquete debe llevar la nueva versión escrita en el sistema
    if "etc/canaryos/version" not in archivos:
        print("AVISO: el overlay no trae etc/canaryos/version; "
              "el aplicador lo escribe igualmente, pero conviene incluirlo.")

    os.makedirs(args.salida, exist_ok=True)
    nombre = f"canaryos-{args.version}.tar.gz"
    paquete = os.path.join(args.salida, nombre)
    with tarfile.open(paquete, "w:gz") as tar:
        for rel in sorted(archivos):
            tar.add(os.path.join(args.overlay, rel), arcname=rel)

    sha = hashlib.sha256(open(paquete, "rb").read()).hexdigest()
    with open(paquete + ".sha256", "w") as f:
        f.write(f"{sha}  {nombre}\n")

    manifiesto = {
        "version": args.version,
        "fecha": args.fecha,
        "notas": args.notas or f"CanaryOS Lite {args.version}",
        "paquete_url": (f"https://github.com/{args.usuario}/{args.repo}"
                        f"/releases/download/v{args.version}/{nombre}"),
        "sha256": sha,
        "reinicio": bool(args.reinicio),
    }
    ruta_man = os.path.join(args.salida, "manifiesto.json")
    with open(ruta_man, "w", encoding="utf-8") as f:
        json.dump(manifiesto, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Paquete:    {paquete} ({os.path.getsize(paquete)} bytes, {len(archivos)} archivos)")
    print(f"SHA256:     {sha}")
    print(f"Manifiesto: {ruta_man}")
    print(f"URL:        {manifiesto['paquete_url']}")
    print("\nSiguientes pasos (ver docs/PUBLICAR-VERSION.md):")
    print(f"1. Crea la Release v{args.version} en GitHub y adjunta {nombre}")
    print("2. Sustituye manifiesto.json en la raíz del repo por el generado y haz push")


if __name__ == "__main__":
    main()
