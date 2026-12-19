# CanaryOS Lite — Actualizaciones 💙💛

Repositorio de actualizaciones de **CanaryOS Lite**, el sistema ligero
para PC viejos creado por Sergio (azul y amarillo canario, aspecto tipo
Windows 7, pensado para procesadores antiguos de 2 núcleos, 1–1,6 GB de
RAM y disco de 10 GB).

Con este repositorio, CanaryOS Update puede avisar solo cuando haya una
versión nueva —como Windows Update— e instalarla dentro del sistema,
sin descargar ISOs ni partes.

> **Estado: borrador preparado, aún sin publicar.**
> Falta crear la cuenta de GitHub de Sergio y subir este repositorio.
> Ver la guía en `docs/GUIA-GITHUB-SERGIO.md`.

## Cómo funciona

1. CanaryOS Lite consulta el manifiesto publicado en este repositorio:
   `manifiesto.json` (la URL se pone en `MANIFEST_URL` de
   `/etc/canaryos/update.conf` en el sistema).
2. Si el manifiesto anuncia una versión mayor que la instalada, salta
   el aviso «Hay una actualización de CanaryOS Lite».
3. Al pulsar **Instalar ahora**, el sistema descarga el paquete
   `.tar.gz` indicado en `paquete_url`, comprueba su **SHA256** contra
   el manifiesto y solo entonces lo aplica, guardando copia de
   seguridad de los archivos sustituidos en
   `/var/backups/canaryos/<fecha>/`.
4. Para revertir la última actualización:
   `sudo canaryos-update-rollback`

## Formato del manifiesto

Es el mismo formato que ya entiende CanaryOS Lite 0.5
(`/usr/share/doc/canaryos/ejemplo-manifiesto.json` en el sistema):

```json
{
  "version": "0.7",
  "fecha": "2026-12-25",
  "notas": "Qué trae esta versión",
  "paquete_url": "https://github.com/Canary-OS/canaryos-lite-updates/releases/download/v0.7/canaryos-0.7.tar.gz",
  "sha256": "<checksum SHA256 del paquete>",
  "reinicio": false
}
```

Campos que usa el sistema: `version` y `paquete_url` y `sha256`
(obligatorios), `notas`, `fecha` y `reinicio` (opcionales). También
acepta `postinst` (ruta de un script ya instalado a ejecutar tras
aplicar), aunque de momento no se usa.

El paquete `.tar.gz` contiene los archivos a sustituir con rutas desde
la raíz del sistema. Ejemplo: `usr/local/bin/canaryos-update`,
`etc/skel/...`. Se extrae sobre `/` tal cual.

## Estructura de este repositorio

```
manifiesto.json            Manifiesto vigente (lo que consulta el sistema)
releases/                  Notas de cada versión publicada
scripts/
  generar-actualizacion.py Crea el paquete .tar.gz, su SHA256 y el manifiesto
  verificar-manifiesto.py  Comprueba que un manifiesto es válido
docs/
  GUIA-GITHUB-SERGIO.md    Cómo crear la cuenta y subir esto a GitHub
  PUBLICAR-VERSION.md      Cómo publicar una versión nueva, paso a paso
ejemplos/
  manifiesto-ejemplo.json  Ejemplo de manifiesto de una versión futura
```

Los paquetes `.tar.gz` de cada versión **no** van en el repositorio:
se suben como archivos adjuntos de cada *Release* de GitHub
(ver `docs/PUBLICAR-VERSION.md`).

## Seguridad

- El sistema verifica el SHA256 antes de tocar nada; si no coincide,
  no aplica la actualización.
- Mejora futura: firmar el manifiesto (minisign/GPG) y verificar la
  firma antes de aplicar.

## Requisitos (borrador, aún no oficiales)

- **Mínimos:** CPU 2 núcleos (Core 2 Duo / Athlon / i3 antiguo),
  RAM 1–1,6 GB, disco 10 GB, pantalla 700×800.
- **Recomendados:** CPU 2–4 núcleos, RAM 1,6 GB, disco 10 GB,
  pantalla 700×800.
- Optimizado para consumir máximo 2–4 núcleos por ser Lite.
