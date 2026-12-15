# Tema SEM132 Moderno para Plone 6

Tema basado en Barceloneta (el tema por defecto de Plone 6). Usa la misma
estructura HTML y cambia solo el diseño mediante CSS, así que es fácil de mantener.

## Instalar

```bash
cd /ruta/donde/descomprimiste/sem132theme
bash instalar.sh
```

Después reinicia Plone y activa **SEM132 Moderno** en
`http://localhost:8080/Plone_prueba132/@@theming-controlpanel`.

## Archivos importantes

| Archivo | Para qué sirve |
|---|---|
| `src/sem132theme/theme/css/sem132.css` | **Todos los estilos.** Aquí cambias colores, fuentes, etc. |
| `src/sem132theme/theme/manifest.cfg` | Nombre del tema y qué CSS carga |
| `src/sem132theme/configure.zcml` | Registra el tema (`++theme++sem132`), la vista `carrusel`, la página `@@sesiones` y sus eventos |
| `src/sem132theme/carrusel.py` / `carrusel.pt` | Vista **Carrusel** de las carpetas (una tarjeta a la vez, avanza cada 5 s) |
| `src/sem132theme/sesiones.py` / `sesiones.pt` | Página **@@sesiones**: sesiones activas, últimas sesiones y último ingreso por usuario |
| `setup.py` | Define el paquete de Python y hace que Plone lo cargue solo |
| `instalar.sh` | Copia el paquete a `~/plone/src` y lo instala |

## Cambiar el diseño

1. En VS Code abre `~/plone/src/sem132theme` (Archivo → Abrir carpeta).
2. Edita la sección **1. VARIABLES** de `sem132.css` (colores, radio, fuente).
3. Guarda y recarga el navegador con **Ctrl+Shift+R**.

No hace falta reiniciar Plone para cambios de CSS. Sí hace falta si cambias
`manifest.cfg`, `configure.zcml`, `setup.py` o cualquier `.py` / `.pt`.

**No cambies `rules` ni `prefix` en `manifest.cfg`:** el tema usa las reglas de
Barceloneta. Si se cambian, el sitio pierde la plantilla (ver el README principal).

## Volver al tema original

En `@@theming-controlpanel` activa **Barceloneta Theme**.
