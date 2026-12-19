# Guía para Sergio: crear la cuenta de GitHub y subir CanaryOS

Esto es lo único que falta para que las actualizaciones salten solas
dentro de CanaryOS, sin descargar partes. La cuenta tiene que ser
tuya, Sergio, porque el repositorio irá a tu nombre. Yago te guía en
cada paso; tú solo tienes que poner tus datos.

## Datos que hacen falta

- **Un email** que uses (ahí llegará el código de confirmación).
- **Un nombre de usuario** para GitHub, por ejemplo `ElvantitoYT`
  (como tu perfil de Xbox) si está libre, u otro que te guste.
- **Una contraseña** para GitHub. La escribes tú en la página segura;
  no la compartas por chat con nadie, ni con Yago.

## Paso 1: crear la cuenta (5 minutos)

1. Entra en https://github.com/signup
2. Escribe tu email y pulsa **Continue**.
3. Crea tu contraseña y pulsa **Continue**.
4. Elige tu nombre de usuario (ej. `ElvantitoYT`) y pulsa **Continue**.
5. Te llegará un código a tu email: escríbelo en la página para
   confirmar la cuenta.
6. Cuando pregunte para qué lo usarás, puedes saltar las preguntas
   (**Skip personalization**).
7. Muy recomendable: activar la verificación en dos pasos en
   *Settings → Password and authentication → Two-factor authentication*,
   con una app de autenticación en tu móvil. Así nadie entra en tu
   cuenta aunque sepa la contraseña.

## Paso 2: crear el repositorio

1. Ya dentro de GitHub, pulsa el **+** de arriba a la derecha y elige
   **New repository**.
2. Nombre del repositorio: `canaryos-lite-updates`
3. Descripción: `Actualizaciones de CanaryOS Lite`
4. Déjalo en **Public** (público): CanaryOS tiene que poder leer el
   manifiesto sin contraseña.
5. **No** marques «Add a README file» (ya llevamos el nuestro).
6. Pulsa **Create repository**.

## Paso 3: subir los archivos

La forma fácil, sin comandos: en la página del repositorio recién
creado, pulsa **uploading an existing file** y arrastra el contenido
de la carpeta `updates-site` (README, manifiesto.json, scripts, docs,
releases, ejemplos). Después pulsa **Commit changes**.

Si prefieres que lo suba Yago por comandos, díselo: te pedirá que
autorizes el acceso desde tu cuenta (nunca tu contraseña por chat).

## Paso 4: comprobar que el manifiesto se lee

La dirección que consultará CanaryOS será:

```
https://raw.githubusercontent.com/TU_Canary-OS/canaryos-lite-updates/main/manifiesto.json
```

(sustituyendo `TU_Canary-OS` por tu nombre de usuario). Si al abrirla en
el navegador se ve el JSON, está bien publicado.

## Paso 5: conectar CanaryOS

Esa URL se pone en el sistema, en `/etc/canaryos/update.conf`:

```
MANIFEST_URL=https://raw.githubusercontent.com/TU_Canary-OS/canaryos-lite-updates/main/manifiesto.json
```

- En las ISO nuevas ya irá puesta de fábrica.
- Los sistemas ya instalados la reciben dentro del primer paquete de
  actualización que incluya ese archivo.

A partir de ahí, cada versión nueva que publiquemos en el repositorio
saltará sola en CanaryOS Update. Cómo publicar cada versión:
`docs/PUBLICAR-VERSION.md`.
