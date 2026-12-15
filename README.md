# Intranet SEM 132 (Plone 6.1)

Intranet de la Dirección del Sistema de Emergencias Médicas (SEM 132), Ministerio de Salud.
Sitio Plone 6.1 Classic UI con un tema propio basado en Barceloneta.

Este repositorio guarda **el código y la documentación**. No guarda la base de datos del sitio
(`Data.fs`), la máquina virtual (`.ova`), el entorno de Python (`venv`) ni contraseñas.

## Qué hay aquí

| Carpeta | Contenido |
|---|---|
| `sem132theme/` | Paquete del tema **SEM132 Moderno**: CSS, imágenes, vista **Carrusel** por unidad y página **@@sesiones** |
| `demo/` | Scripts para cargar, borrar y exportar el contenido de demostración de las 17 unidades, publicar unidades y crear el usuario de prueba |
| `herramientas/` | `reaplicar_tema.py`: vuelve a aplicar el tema si Plone se queda sin plantilla |
| `docs/` | Guía del carrusel y del contenido de demostración, textos por unidad y capturas |

## Instalar en una máquina con Plone

Se asume Plone en `~/plone` (venv en `~/plone/venv`, instancia en `~/plone/instance`, sitio `Plone_prueba132`).

```bash
# 1. Clonar
git clone https://github.com/Brandonmejia19/intranet-sem132-plone.git
cd intranet-sem132-plone

# 2. Detener Plone y respaldar la base de datos
pkill -f runwsgi; sleep 2
mkdir -p ~/respaldos && cp ~/plone/instance/var/filestorage/Data.fs ~/respaldos/Data.fs.$(date +%Y%m%d-%H%M)

# 3. Instalar el tema (lo copia a ~/plone/src/sem132theme y lo instala en modo editable)
bash sem132theme/instalar.sh

# 4. (Opcional) contenido de demostración, usuario de prueba
mkdir -p ~/plone/demo && cp demo/*.py ~/plone/demo/
cd ~/plone
venv/bin/zconsole run instance/etc/zope.conf demo/cargar_demo.py
venv/bin/zconsole run instance/etc/zope.conf demo/crear_usuario_prueba.py

# 5. Arrancar Plone
nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &
```

La primera vez, activa **SEM132 Moderno** en `http://localhost:8080/Plone_prueba132/@@theming-controlpanel`.

### Actualizar una máquina que ya tiene el tema

```bash
cd intranet-sem132-plone && git pull
cp -r sem132theme/src/sem132theme/* ~/plone/src/sem132theme/src/sem132theme/
# Si cambiaron .py, .pt o .zcml: reiniciar Plone. Si solo cambió el CSS: Ctrl+Shift+R en el navegador.
```

## Funciones del tema

- **Diseño:** colores institucionales (`#1b3c71`), logo SEM 132, banner con foto por sección, responsive.
  Todo el estilo está en `sem132theme/src/sem132theme/theme/css/sem132.css`.
- **Carrusel por unidad** (`carrusel.py`, `carrusel.pt`, sección 16 del CSS): una tarjeta a la vez,
  avanza sola cada 5 s (`data-intervalo` en `carrusel.pt`), con flechas, pausa, puntos y deslizamiento.
  Se activa en cada carpeta con **Mostrar → Carrusel**.
- **Sesiones de la intranet** (`sesiones.py`, `sesiones.pt`, sección 17 del CSS): página
  `http://localhost:8080/Plone_prueba132/@@sesiones`, solo para administradores, con:
  - **Sesiones activas:** usuarios con actividad en los últimos 15 minutos (`MINUTOS_ACTIVA`), página e IP.
  - **Últimas sesiones:** los 50 inicios de sesión más recientes, con cierre, duración e IP
    (se guardan los últimos 300 en el sitio).
  - **Último ingreso de cada usuario.**

  Notas: la lista de activas está en memoria y se vacía al reiniciar Plone; el historial empieza a
  llenarse desde que se instala esta versión. Las IP se ven como `10.0.2.2` cuando se entra desde
  Windows a la máquina virtual (por la red NAT de VirtualBox).

## Reglas para no romper el tema

- **No edites `manifest.cfg`** salvo que sepas lo que haces. Debe usar las reglas de Barceloneta:
  ```
  rules = /++theme++barceloneta/rules.xml
  prefix = /++theme++barceloneta
  ```
  Si el sitio se ve "sin plantilla" (menú sin barra azul, sin banner), restaura ese archivo desde
  este repositorio y ejecuta, con Plone detenido:
  `venv/bin/zconsole run instance/etc/zope.conf /ruta/a/herramientas/reaplicar_tema.py`
- **No instales el zip viejo `4-sem132theme.zip`** encima de esta versión: trae un CSS sin carrusel.
- Los cambios de diseño van en `sem132.css`. Haz el cambio en una rama o avisa en el commit qué tocaste.

## Documentación

- [Guía del carrusel y del contenido de demostración](docs/guia-carrusel-y-contenido-demo.md)
- [Textos de demostración por unidad](docs/texto-demo-por-unidad.md)
- Guía técnica, recomendaciones y bitácora de instalación: en la carpeta de Drive del proyecto
  ("Intranet SEM 132 - Plone en VirtualBox").
