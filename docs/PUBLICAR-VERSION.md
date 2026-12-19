# Publicar una versión nueva de CanaryOS Lite

Cuando una versión esté probada (ej. la 0.7 tras corregir los fallos
que Sergio encuentre en la 0.6), se publica así para que salte sola
en CanaryOS Update:

## 1. Generar el paquete y el manifiesto

El paquete se hace desde el *overlay* de la versión (la carpeta con
los archivos a sustituir, rutas desde la raíz). Importante: el overlay
debe incluir `etc/canaryos/update.conf` con la `MANIFEST_URL` ya
puesta, para que los sistemas instalados queden conectados.

```bash
cd updates-site
python3 scripts/generar-actualizacion.py \
    --version 0.7 \
    --overlay /ruta/al/overlay07 \
    --usuario TU_Canary-OS_GITHUB \
    --notas "Qué trae esta versión, en español" \
    --salida dist
python3 scripts/verificar-manifiesto.py dist/manifiesto.json --version-actual 0.6
```

Esto crea `dist/canaryos-0.7.tar.gz`, su `.sha256` y
`dist/manifiesto.json` con la URL y el checksum ya calculados.

## 2. Crear la Release en GitHub

1. En el repositorio, pestaña **Releases → Draft a new release**.
2. Etiqueta (*tag*): `v0.7`. Título: `CanaryOS Lite 0.7`.
3. Escribe las notas de la versión (también se guardan en
   `releases/v0.7.md` de este repositorio).
4. Adjunta el archivo `canaryos-0.7.tar.gz` (y su `.sha256` si quieres).
5. Pulsa **Publish release**.

La URL del paquete queda así, y es la que lleva el manifiesto:
`https://github.com/TU_Canary-OS/canaryos-lite-updates/releases/download/v0.7/canaryos-0.7.tar.gz`

## 3. Actualizar el manifiesto del repositorio

Sustituye `manifiesto.json` de la raíz por el generado en `dist/` y
haz *commit/push* (o súbelo desde la web de GitHub). En cuanto esté,
los CanaryOS instalados verán el aviso en su siguiente comprobación
(al iniciar sesión o una vez al día).

## 4. Comprobación final

- Abre la URL *raw* del manifiesto y verifica que muestra la versión nueva.
- En una máquina virtual con la versión anterior instalada y la
  `MANIFEST_URL` puesta, abre CanaryOS Update: debe ofrecer la
  actualización con **Instalar ahora / Más tarde**, sin nombres
  técnicos, y aplicarla tras verificar el SHA256.

## Notas

- No subas los `.tar.gz` al repositorio (van en Releases); `dist/`
  está en `.gitignore`.
- Si algo sale mal en una versión publicada, se puede revertir en cada
  sistema con `sudo canaryos-update-rollback`, y en el repositorio
  basta volver a poner el manifiesto anterior para que deje de ofrecerse.
- Mejora futura: firmar el manifiesto (minisign/GPG).
