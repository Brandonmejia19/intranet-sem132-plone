# Intranet SEM 132: contenido de demostración y carrusel por unidad

8 de diciembre de 2026

## Resumen

Esta guía agrega dos cosas a la Intranet SEM 132 (Plone 6.1 en la máquina virtual):

1. **Contenido de demostración** en las 17 unidades de la estructura actual del sitio, para ver cómo se vería la intranet en producción. Los objetivos y funciones salen del *Manual de organización y funciones de la DSEM* (Acuerdo n.º 35, 13/03/2026). Los anuncios, eventos, documentos, extensiones y correos son **ficticios**. No se inventaron nombres de personas: la jefatura aparece como "Jefe de la Unidad de …".
2. **Una vista "Carrusel"** para las carpetas. Cada unidad muestra sus páginas, anuncios y eventos en tarjetas, **una a la vez**: avanzan solas cada 5 segundos y también se mueven a mano (flechas, puntos, teclado o deslizando con el dedo), en vez de tener que bajar por la página o abrir menús.

**Estado actual en tu máquina virtual (8 de diciembre de 2026):**

- Se cargaron **85 elementos** (5 por unidad × 17 unidades) y las 17 carpetas de unidad ya tienen la vista Carrusel.
- La *Unidad de Gestión de Emergencias Médicas* (en Gerencia Médica) era una **página**, no una carpeta. El script creó la carpeta `/prueba1/unidad-de-gestion-de-emergencias-medicas` con el mismo título y movió la página original dentro. Esa página aparece como una tarjeta más, así que esa unidad tiene 6 tarjetas.
- Antes de cargar se guardaron copias de seguridad en `~/respaldos`: la base de datos (`Data.fs.antes-demo-FECHA`) y el CSS anterior (`sem132.css.antes-carrusel`).
- Las carpetas de unidad están en estado **Privado**: para verlas hay que iniciar sesión. Si quieres que se vean sin sesión, usa `publicar_unidades.py` (sección "Borrar la demo y usar el carrusel en otras carpetas").
- Para rehacer todo en otra máquina solo necesitas el archivo `sem132-carrusel-demo.zip`, que está en tu carpeta Descargas de Windows.

## Cómo se ve: capturas

Capturas tomadas el 8 de diciembre de 2026 de una copia exacta de tu sitio (la base de datos de la máquina virtual), con sesión iniciada como el usuario de prueba. Por eso a la izquierda aparece la barra de edición de Plone; un visitante sin sesión no la ve.

**1. Página de una unidad en computadora (Unidad de Informática).** El carrusel ocupa el centro y muestra una tarjeta a la vez. Arriba dice en cuál vas ("1 de 5") y cada cuánto avanza, con los botones anterior, pausa y siguiente. Abajo están los puntos: se puede hacer clic en cualquiera para saltar a esa tarjeta.

![Unidad de Informática en computadora con el carrusel de una tarjeta](capturas/01-unidad-informatica-escritorio.png)

**2. El carrusel en la tarjeta 3 (Evento).** Avanza solo cada 5 segundos y, después de la última, vuelve a la primera. Se detiene mientras el mouse está encima, al tocarlo en el celular o con el botón de pausa. Cada tipo tiene su color: evento en verde azulado, con fecha y hora; página en azul institucional; anuncio en rojo.

![Carrusel en la tarjeta 3, un evento](capturas/02-carrusel-deslizado.png)

**3. Menú Mostrar con la vista Carrusel marcada.** Así se activa o se quita el carrusel en cualquier carpeta.

![Menú Mostrar con Carrusel marcado](capturas/03-menu-mostrar-carrusel.png)

**4. Al hacer clic en una tarjeta se abre el elemento completo.** Aquí, el evento "Mantenimiento programado de servidores".

![Evento abierto desde su tarjeta](capturas/04-tarjeta-evento-abierta.png)

**5. Página "Quiénes somos" de la unidad,** con el objetivo y las funciones tomados del manual.

![Página Quiénes somos de la unidad](capturas/05-pagina-quienes-somos.png)

**6. Unidad de Gestión de Emergencias Médicas.** Era una página; ahora es una carpeta con 6 tarjetas: la página original y las 5 de la demo.

![Unidad de Gestión de Emergencias Médicas con 6 tarjetas](capturas/06-unidad-gestion-emergencias.png)

**7. La misma unidad en el celular.** La tarjeta ocupa todo el ancho y se mueve sola, con los botones o deslizando con el dedo. En pantallas pequeñas solo dice "1 de 5" para que el texto no se parta en varias líneas. Se probó en anchos de 320, 360, 390 y 412 px (celulares), 768 y 1024 px (tablet) y 1366 y 1920 px (computadora), en las 17 unidades, sin nada que se salga de la pantalla.

![Unidad de Informática en el celular](capturas/07-unidad-informatica-celular.png)

## Usuario de prueba

Para que revises la intranet tú mismo, se creó en tu Plone el usuario **prueba.sem132** (nombre visible: "Usuario de prueba SEM 132").

- **Dónde está la contraseña:** se genera al azar y se guardó en la máquina virtual, en `~/plone/demo/usuario_prueba.txt`. Para verla, abre una terminal en Ubuntu y escribe `cat ~/plone/demo/usuario_prueba.txt`. No se escribe en esta guía porque la guía se sube a Drive.
- **Cómo entrar:** en Windows o en Ubuntu, abre `http://localhost:8080/Plone_prueba132/login`, escribe el usuario y la contraseña del archivo.
- **Qué puede hacer:** ver lo privado, crear y editar páginas, anuncios y eventos, cambiar la vista con **Mostrar** y publicar (roles Miembro, Lector, Colaborador, Editor y Revisor). **No** puede entrar a la Configuración del sitio ni crear usuarios.
- **Cambiar la contraseña:** vuelve a ejecutar el script; genera una nueva y actualiza el archivo. También puedes cambiarla desde Plone: menú del usuario → **Preferencias** → **Contraseña**.
- **Quitar el usuario:** Configuración del sitio → **Usuarios y grupos** → marca *prueba.sem132* → **Eliminar**.

Comando para crearlo o renovar la contraseña:

```bash
cd ~/plone && pkill -f runwsgi; sleep 2
venv/bin/zconsole run instance/etc/zope.conf demo/crear_usuario_prueba.py 2>&1 | grep -v -i warn
nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &
```

```python
# -*- coding: utf-8 -*-
"""Crea (o renueva) un usuario de prueba para revisar la intranet y el carrusel.

Uso (con Plone DETENIDO):
    pkill -f runwsgi
    cd ~/plone && venv/bin/zconsole run instance/etc/zope.conf demo/crear_usuario_prueba.py
    nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &

- Usuario: prueba.sem132
- Contraseña: se genera al azar cada vez que se ejecuta. Se muestra en la terminal
  y se guarda en ~/plone/demo/usuario_prueba.txt (solo lo puede leer tu usuario).
- Roles: Miembro, Lector, Colaborador, Editor y Revisor en todo el sitio. Puede ver
  lo privado, crear y editar contenido, cambiar la vista (Mostrar) y publicar.
  No puede entrar a la Configuración del sitio.
Para quitarlo: Configuración del sitio -> Usuarios y grupos -> marcar el usuario -> Eliminar.
"""
import os
import secrets
import sys

import transaction
from AccessControl.SecurityManagement import newSecurityManager
from AccessControl.SpecialUsers import system
from plone import api
from Testing.makerequest import makerequest
from zope.component.hooks import setSite

SITIO = "Plone_prueba132"
USUARIO = "prueba.sem132"
CORREO = "prueba@sem132.demo"
ROLES = ["Member", "Reader", "Contributor", "Editor", "Reviewer"]

# Carpeta donde se guarda la contraseña: la misma del script (zconsole no define __file__)
rutas = [os.path.dirname(os.path.abspath(a)) for a in sys.argv if a.endswith(".py")]
carpeta = next((r for r in rutas if os.path.isdir(r)), os.path.expanduser("~/plone/demo"))
archivo = os.path.join(carpeta, "usuario_prueba.txt")

app = makerequest(app)  # noqa: F821
newSecurityManager(None, system)
sitio = app[SITIO]
setSite(sitio)

clave = "Sem132-" + secrets.token_urlsafe(9)
if api.user.get(username=USUARIO) is None:
    api.user.create(email=CORREO, username=USUARIO, password=clave,
                    properties={"fullname": "Usuario de prueba SEM 132"})
    accion = "creado"
else:
    sitio.acl_users.source_users.userSetPassword(USUARIO, clave)
    accion = "ya existía: se le asignó una contraseña nueva"
api.user.grant_roles(username=USUARIO, roles=ROLES)
transaction.commit()

with open(archivo, "w", encoding="utf-8") as f:
    f.write("Intranet SEM 132 - usuario de prueba\n")
    f.write("Dirección: http://localhost:8080/%s/login\n" % SITIO)
    f.write("Usuario:   %s\n" % USUARIO)
    f.write("Clave:     %s\n" % clave)
os.chmod(archivo, 0o600)

print("Usuario %s %s." % (USUARIO, accion))
print("Roles: %s" % ", ".join(ROLES))
print("Contraseña: %s" % clave)
print("Guardada en: %s" % archivo)
```

## Las 5 tarjetas que tendrá cada unidad

| Orden | Tarjeta | Tipo en Plone | Id (dirección) | Contenido | Color de la franja |
| --- | --- | --- | --- | --- | --- |
| 1 | Quiénes somos | Página | `quienes-somos` | Objetivo y funciones principales, tomados del manual | Azul institucional #1b3c71 |
| 2 | Anuncio | Noticia | `anuncio` | Un aviso propio de la unidad, con fecha de diciembre de 2026 | Color de acento del tema |
| 3 | Evento | Evento | `evento` | Reunión, capacitación o actividad con fecha, hora y lugar; también aparece en "Próximos eventos" | Verde azulado #0e7490 |
| 4 | Documentos y formularios | Página | `documentos-y-formularios` | Tres formularios o guías de uso frecuente (en producción serían archivos descargables) | Azul institucional |
| 5 | Contacto | Página | `contacto` | Jefe de la unidad (sin nombre), extensión, correo, ubicación y horario | Azul institucional |

Cada tarjeta muestra el tipo con un icono, la fecha (en anuncios y eventos), el título, la descripción y "Ver más →". Al hacer clic se abre la página completa.

Todo lo creado lleva la etiqueta (Subject) **demo**: así se puede borrar en un paso sin tocar lo que ustedes publiquen después. Las extensiones (1101 a 1307) y los correos `@sem132.demo` son de ejemplo y no existen.

## Archivos nuevos y dónde quedan

Todas las rutas son dentro de `~/plone` en la máquina virtual (`/home/vboxuser/plone`).

| Archivo | Nuevo o modificado | Para qué sirve |
| --- | --- | --- |
| `src/sem132theme/src/sem132theme/carrusel.py` | Nuevo | Lee el contenido de la carpeta y arma los datos de cada tarjeta |
| `src/sem132theme/src/sem132theme/carrusel.pt` | Nuevo | Plantilla HTML del carrusel (tarjetas, flechas y puntos) |
| `src/sem132theme/src/sem132theme/configure.zcml` | Modificado | Registra la vista `carrusel` y la agrega al menú **Mostrar** |
| `src/sem132theme/src/sem132theme/theme/css/sem132.css` | Modificado | Nueva sección **16. CARRUSEL POR UNIDAD** al final del archivo; en la sección 9 se agregó una regla para que los títulos largos no se salgan en el celular |
| `demo/contenido_demo.py` | Nuevo | Solo datos: textos de las 17 unidades |
| `demo/cargar_demo.py` | Nuevo | Crea el contenido en Plone y pone la vista Carrusel |
| `demo/borrar_demo.py` | Nuevo | Borra todo lo que tiene la etiqueta demo |
| `demo/exportar_texto_demo.py` | Nuevo | Genera `demo/texto_demo.md` con todos los textos, para copiarlos a mano |
| `demo/publicar_unidades.py` | Nuevo (opcional) | Publica las secciones y carpetas de unidad que sigan privadas |
| `demo/texto_demo.md` | Generado | Todos los textos de la demo en formato Markdown |
| `demo/crear_usuario_prueba.py` | Nuevo | Crea el usuario de prueba prueba.sem132 y guarda su contraseña en demo/usuario\_prueba.txt |

El zip `sem132-carrusel-demo.zip` trae estos archivos con esa misma estructura, así que se descomprime directamente dentro de `~/plone`.

## Instalar el carrusel y cargar la demo: comandos

Esto ya está hecho en tu máquina virtual. Sirve para repetirlo en otra instalación o después de restaurar un respaldo.

**Requisitos:** el tema `sem132theme` instalado (guía técnica anterior), la carpeta compartida de Descargas montada en `/media/sf_Downloads` y el zip copiado ahí.

### Paso a paso

1. Abre una terminal en Ubuntu y detén Plone (los scripts necesitan la base de datos libre):

```bash
cd ~/plone
pkill -f runwsgi
sleep 2
```

2. Haz respaldo de la base de datos y del CSS:

```bash
mkdir -p ~/respaldos
cp instance/var/filestorage/Data.fs ~/respaldos/Data.fs.antes-demo-$(date +%Y%m%d-%H%M)
cp src/sem132theme/src/sem132theme/theme/css/sem132.css ~/respaldos/sem132.css.antes-carrusel
```

3. Descomprime el paquete dentro de `~/plone` (sobrescribe los 4 archivos del tema y crea la carpeta `demo`):

```bash
cp /media/sf_Downloads/sem132-carrusel-demo.zip /tmp/
python3 -m zipfile -e /tmp/sem132-carrusel-demo.zip .
```

4. Carga el contenido de demostración:

```bash
venv/bin/zconsole run instance/etc/zope.conf demo/cargar_demo.py 2>&1 | grep -v -i warn
```

Debe terminar con `LISTO: 85 elementos creados.` Si lo vuelves a ejecutar, no duplica nada: dice `LISTO: 0 elementos creados.` Si alguna unidad no se encuentra, la lista al final con el motivo.

5. Genera el texto para copiar a mano (no necesita Plone):

```bash
cd demo && python3 exportar_texto_demo.py && cd ..
```

6. Arranca Plone otra vez:

```bash
nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &
```

7. Revisa, con sesión iniciada, por ejemplo `http://localhost:8080/Plone_prueba132/unidad-de-calidad/unidad-de-informatica`. Desde Windows funciona la misma dirección gracias a la redirección de puertos. Si Firefox ofrece traducir la página al inglés, elige "No traducir nunca este sitio" para ver los textos originales.

### Todo en un solo comando

Es el que se usó en tu máquina:

```bash
cd ~/plone && pkill -f runwsgi; sleep 2; mkdir -p ~/respaldos && cp instance/var/filestorage/Data.fs ~/respaldos/Data.fs.antes-demo-$(date +%Y%m%d-%H%M) && cp src/sem132theme/src/sem132theme/theme/css/sem132.css ~/respaldos/sem132.css.antes-carrusel && cp /media/sf_Downloads/sem132-carrusel-demo.zip /tmp/ && python3 -m zipfile -e /tmp/sem132-carrusel-demo.zip . && venv/bin/zconsole run instance/etc/zope.conf demo/cargar_demo.py 2>&1 | grep -v -i warn && (cd demo && python3 exportar_texto_demo.py) && (nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &)
```

### Volver atrás

Con Plone detenido, copia el respaldo encima de la base de datos y el CSS anterior encima del actual:

```bash
cd ~/plone && pkill -f runwsgi; sleep 2
cp ~/respaldos/Data.fs.antes-demo-FECHA instance/var/filestorage/Data.fs
cp ~/respaldos/sem132.css.antes-carrusel src/sem132theme/src/sem132theme/theme/css/sem132.css
nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &
```

Cambia `FECHA` por la del archivo que aparece con `ls ~/respaldos`.

### Script: cargar\_demo.py

Busca cada unidad por su nombre (sin importar mayúsculas ni tildes), crea las 5 tarjetas y pone la vista Carrusel. Los textos los toma de `contenido_demo.py`. Para cambiar el nombre del sitio, edita la línea `SITIO = "Plone_prueba132"`.

```python
# -*- coding: utf-8 -*-
"""Carga el contenido de demostración en cada unidad y activa el carrusel.

Uso (con Plone DETENIDO):
    pkill -f runwsgi
    cd ~/plone && venv/bin/zconsole run instance/etc/zope.conf demo/cargar_demo.py
    nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &

Qué hace, para cada una de las 17 unidades:
  1. Busca la carpeta de la unidad por su nombre (sin importar mayúsculas ni tildes).
  2. Crea 5 elementos: Quiénes somos, Anuncio, Evento, Documentos y formularios, Contacto.
     Todos llevan la etiqueta "demo" para poder borrarlos con borrar_demo.py.
  3. Cambia la vista de la carpeta a "Carrusel".
Si un elemento ya existe, no lo toca (se puede ejecutar varias veces).
"""
import os
import sys
import unicodedata
from datetime import datetime

import pytz
import transaction
from DateTime import DateTime
from plone import api
from plone.app.textfield.value import RichTextValue
from Testing.makerequest import makerequest
from zope.component.hooks import setSite

SITIO = "Plone_prueba132"
VISTA = "carrusel"
ZONA = pytz.timezone("America/El_Salvador")

# --- cargar los datos desde contenido_demo.py (misma carpeta que este script)
# zconsole no define __file__: se busca la ruta del script entre los argumentos
rutas = [os.path.dirname(os.path.abspath(a)) for a in sys.argv if a.endswith(".py")]
for ruta in rutas + [os.path.join(os.getcwd(), "demo"), os.path.expanduser("~/plone/demo")]:
    if ruta and ruta not in sys.path:
        sys.path.insert(0, ruta)
from contenido_demo import HORARIO, UBICACION, UNIDADES  # noqa: E402

PALABRA_SECCION = {"direccion": "direccion", "medica": "gerencia medica",
                   "administrativa": "gerencia administrativa"}


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto or "")
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return " ".join(texto.lower().split())


def html(texto):
    return RichTextValue(texto, "text/html", "text/x-html-safe")


def fecha_local(texto):
    return ZONA.localize(datetime.strptime(texto, "%Y-%m-%d %H:%M"))


def crear(contenedor, id_, tipo, titulo, descripcion, **datos):
    if id_ in contenedor.objectIds():
        return None
    obj = api.content.create(container=contenedor, type=tipo, id=id_, title=titulo,
                             description=descripcion, safe_id=False, **datos)
    obj.setSubject(["demo"])
    try:
        api.content.transition(obj=obj, transition="publish")
    except Exception:
        pass  # el tipo no tiene ese flujo o ya está publicado
    obj.reindexObject()
    return obj


def asegurar_carpeta(seccion, unidad, datos):
    """Si la unidad es una página (no carpeta), crea una carpeta y mete la página dentro."""
    if getattr(unidad, "isPrincipiaFolderish", False):
        return unidad
    posicion = seccion.getObjectPosition(unidad.getId())
    nuevo_id = normalizar(datos["nombre"]).replace(" ", "-").replace("(", "").replace(")", "")
    if nuevo_id in seccion.objectIds():
        nuevo_id += "-unidad"
    carpeta_u = api.content.create(container=seccion, type="Folder", id=nuevo_id,
                                   title=unidad.Title(), safe_id=False)
    try:
        api.content.transition(obj=carpeta_u, transition="publish")
    except Exception:
        pass
    api.content.move(source=unidad, target=carpeta_u)
    seccion.moveObjectToPosition(carpeta_u.getId(), posicion)
    print("   - '%s' era una página: se creó la carpeta /%s y la página quedó dentro"
          % (unidad.Title(), nuevo_id))
    return carpeta_u


def llenar_unidad(carpeta_u, d):
    creados = 0
    funciones = "".join("<li>%s</li>" % f for f in d["funciones"])
    nota = ("Fuente: Manual de organización y funciones de la Dirección del Sistema de "
            "Emergencias Médicas, Acuerdo n.º 35 (2026)." if d["fuente"] == "manual"
            else "Texto de ejemplo: el manual no detalla las funciones de esta unidad.")
    if crear(carpeta_u, "quienes-somos", "Document", "Quiénes somos",
             "Objetivo y funciones principales de la unidad.",
             text=html("<h2>Objetivo</h2><p>%s</p><h2>Funciones principales</h2><ul>%s</ul>"
                       "<p><em>%s</em></p>" % (d["objetivo"], funciones, nota))):
        creados += 1

    a = d["anuncio"]
    anuncio = crear(carpeta_u, "anuncio", "News Item", a["titulo"], a["descripcion"],
                    text=html("<p>%s</p>" % a["texto"]))
    if anuncio:
        anuncio.setEffectiveDate(DateTime(a["fecha"] + " 08:00 GMT-6"))
        anuncio.reindexObject()
        creados += 1

    e = d["evento"]
    if crear(carpeta_u, "evento", "Event", e["titulo"], e["descripcion"],
             start=fecha_local(e["inicio"]), end=fecha_local(e["fin"]),
             location=e["lugar"], text=html("<p>%s</p>" % e["texto"])):
        creados += 1

    docs = "".join("<li><strong>%s</strong>: %s</li>" % (n, t) for n, t in d["documentos"])
    if crear(carpeta_u, "documentos-y-formularios", "Document", "Documentos y formularios",
             "Formularios, guías e informes de uso frecuente.",
             text=html("<p>Documentos de uso frecuente de la unidad "
                       "(en producción, cada uno sería un archivo descargable):</p><ul>%s</ul>" % docs)):
        creados += 1

    if crear(carpeta_u, "contacto", "Document", "Contacto",
             "Jefatura, extensión, correo y horario de atención.",
             text=html("<ul><li><strong>Jefatura:</strong> Jefe de la %s</li>"
                       "<li><strong>Extensión:</strong> %s</li>"
                       "<li><strong>Correo:</strong> %s</li>"
                       "<li><strong>Ubicación:</strong> %s</li>"
                       "<li><strong>Horario:</strong> %s</li></ul>"
                       "<p><em>Extensión y correo de ejemplo.</em></p>"
                       % (d["nombre"], d["extension"], d["correo"], UBICACION, HORARIO))):
        creados += 1

    if not carpeta_u.Description():
        carpeta_u.setDescription(d["descripcion"])
    carpeta_u.setLayout(VISTA)
    carpeta_u.reindexObject()
    return creados


def main(app):
    app = makerequest(app)
    admin = app.acl_users.getUsers()[0] if app.acl_users.getUsers() else None
    from AccessControl.SecurityManagement import newSecurityManager
    if admin is not None:
        newSecurityManager(None, admin.__of__(app.acl_users))
    sitio = app[SITIO]
    setSite(sitio)

    # La vista "Carrusel" aparece en el menú Mostrar de las carpetas
    fti = api.portal.get_tool("portal_types")["Folder"]
    if VISTA not in fti.view_methods:
        fti.view_methods = tuple(fti.view_methods) + (VISTA,)
        print("Vista '%s' agregada al menú Mostrar de las carpetas." % VISTA)

    secciones = [s for s in sitio.objectValues() if getattr(s, "portal_type", "") == "Folder"]
    total, faltan = 0, []
    for d in UNIDADES:
        palabra = PALABRA_SECCION[d["seccion"]]
        seccion = next((s for s in secciones if palabra in normalizar(s.Title())), None)
        if seccion is None:
            faltan.append("%s (no encontré la sección '%s')" % (d["nombre"], palabra))
            continue
        unidad = next((u for u in seccion.objectValues()
                       if all(c in normalizar(u.Title()) for c in d["claves"])), None)
        if unidad is None:
            faltan.append("%s (no está en %s)" % (d["nombre"], seccion.Title()))
            continue
        print("* %s  ->  /%s/%s" % (d["nombre"], seccion.getId(), unidad.getId()))
        carpeta_u = asegurar_carpeta(seccion, unidad, d)
        n = llenar_unidad(carpeta_u, d)
        print("   %d elementos nuevos" % n)
        total += n

    transaction.commit()
    print("\nLISTO: %d elementos creados." % total)
    if faltan:
        print("Unidades no encontradas:\n  - " + "\n  - ".join(faltan))


main(app)  # noqa: F821  ('app' lo pone zconsole)
```

### Datos: contenido\_demo.py

Este archivo solo tiene datos. Para cambiar un texto, edita este archivo y vuelve a ejecutar los scripts. Ojo: `cargar_demo.py` no modifica lo que ya existe. Para que tome un texto nuevo, primero borra la demo con `borrar_demo.py`, o cambia el texto a mano en Plone. Así es la entrada de una unidad (Informática); las 17 tienen las mismas claves:

```python
{
    "seccion": "administrativa",          # direccion | medica | administrativa
    "claves": ["informatica"],            # palabras que debe tener el título de la carpeta en Plone
    "nombre": "Unidad de Informática",
    "descripcion": "Soporte técnico, sistemas institucionales y equipos informáticos.",
    "fuente": "ejemplo",                  # "manual" o "ejemplo" (el manual no la detalla)
    "objetivo": "Gestionar el soporte técnico, los sistemas y la infraestructura informática...",
    "funciones": [
        "Brindar soporte técnico a usuarios y equipos.",
        "Administrar los sistemas institucionales en coordinación con la DTIC del MINSAL.",
        "Velar por el respaldo y la seguridad de la información.",
        "Mantener la intranet y las herramientas de trabajo en línea.",
    ],
    "extension": "1304",
    "correo": "informatica@sem132.demo",
    "anuncio": {
        "titulo": "Nueva Intranet SEM 132 en fase de pruebas",
        "descripcion": "Esta intranet reúne documentos, avisos y accesos de todas las unidades.",
        "texto": "La Unidad de Informática presenta la nueva intranet institucional...",
        "fecha": "2026-12-07",
    },
    "evento": {
        "titulo": "Mantenimiento programado de servidores",
        "descripcion": "Algunos sistemas no estarán disponibles durante la ventana de mantenimiento.",
        "texto": "Se actualizarán servidores y respaldos...",
        "inicio": "2026-12-13 22:00",
        "fin": "2026-12-14 02:00",
        "lugar": "Centro de datos",
    },
    "documentos": [
        ("Solicitud de soporte técnico", "Cómo reportar una falla."),
        ("Política de uso de equipos y correo institucional", "Normas para el personal."),
        ("Guía de uso de la intranet", "Cómo publicar en su unidad."),
    ],
},
```

### Script: exportar\_texto\_demo.py

Genera `demo/texto_demo.md` con todos los textos de la demo, para copiarlos a mano en Plone o en un documento. Es el mismo texto que aparece al final de esta guía.

```python
# -*- coding: utf-8 -*-
"""Genera texto_demo.md con todo el contenido de demostración, por si se quiere
cargar a mano en Plone o copiar a un documento. No necesita Plone.

Uso:
    cd ~/plone/demo && python3 exportar_texto_demo.py
"""
from contenido_demo import HORARIO, SECCIONES, UBICACION, UNIDADES


def unidad_md(d):
    nota = ("Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026)."
            if d["fuente"] == "manual" else "Texto de ejemplo: el manual no detalla esta unidad.")
    a, e = d["anuncio"], d["evento"]
    lineas = [
        "### %s" % d["nombre"],
        "",
        "Descripción de la carpeta: %s" % d["descripcion"],
        "",
        "**1. Quiénes somos** (Página)",
        "",
        "Objetivo: %s" % d["objetivo"],
        "",
        "Funciones principales:",
        "",
    ]
    lineas += ["- %s" % f for f in d["funciones"]]
    lineas += [
        "",
        "_%s_" % nota,
        "",
        "**2. Anuncio** (Noticia, %s): %s" % (a["fecha"], a["titulo"]),
        "",
        "Descripción: %s" % a["descripcion"],
        "",
        "Texto: %s" % a["texto"],
        "",
        "**3. Evento** (%s a %s, %s): %s" % (e["inicio"], e["fin"][-5:], e["lugar"], e["titulo"]),
        "",
        "Descripción: %s" % e["descripcion"],
        "",
        "Texto: %s" % e["texto"],
        "",
        "**4. Documentos y formularios** (Página)",
        "",
    ]
    lineas += ["- **%s**: %s" % (n, t) for n, t in d["documentos"]]
    lineas += [
        "",
        "**5. Contacto** (Página)",
        "",
        "- Jefatura: Jefe de la %s" % d["nombre"],
        "- Extensión: %s (ejemplo)" % d["extension"],
        "- Correo: %s (ejemplo)" % d["correo"],
        "- Ubicación: %s" % UBICACION,
        "- Horario: %s" % HORARIO,
        "",
    ]
    return "\n".join(lineas)


def generar(seccion=None):
    partes = []
    for clave, titulo in SECCIONES.items():
        if seccion and clave != seccion:
            continue
        partes.append("## %s\n" % titulo)
        partes += [unidad_md(d) for d in UNIDADES if d["seccion"] == clave]
    return "\n".join(partes)


if __name__ == "__main__":
    with open("texto_demo.md", "w", encoding="utf-8") as f:
        f.write("# Contenido de demostración por unidad\n\n" + generar())
    print("Generado texto_demo.md")
```

## Código del carrusel agregado al tema y qué tocar

El carrusel es una **vista** del paquete del tema. Plone la ofrece en el menú **Mostrar** de cualquier carpeta, igual que "Vista de listado" o "Vista de resumen". Son cuatro piezas: la clase Python, la plantilla, el registro en ZCML y el CSS.

**Cuándo reiniciar Plone:**

- Si cambias `carrusel.py`, `carrusel.pt` o `configure.zcml`, reinicia Plone: `pkill -f runwsgi` y luego `nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &`.
- Si solo cambias `sem132.css`, basta con recargar el navegador sin caché (Ctrl+Shift+R).

### Qué tocar para cada cambio

| Quiero cambiar… | Archivo | Qué editar |
| --- | --- | --- |
| Cada cuánto avanza solo (ahora 5 s) | `carrusel.pt` | `data-intervalo="5000"` en la etiqueta `<section class="sem-carrusel" …>`, en milisegundos: `8000` = 8 s. Con `0` no se mueve solo, y el texto "avanza cada…" y el botón de pausa se ocultan |
| Cuántas tarjetas se ven a la vez (ahora 1) | `sem132.css`, sección 16 | `--sem-tarjeta-ancho: 100%` en `.sem-carrusel`. Para 2 tarjetas: `calc(50% - 8px)` |
| Color de la franja por tipo | `sem132.css`, sección 16 | Las reglas `.sem-tarjeta--pagina`, `--anuncio`, `--evento`, `--carpeta`, `--archivo` |
| Altura mínima de la tarjeta | `sem132.css`, sección 16 | `min-height: 220px` en `.sem-tarjeta__enlace` |
| Tamaño de los botones en el celular | `sem132.css`, sección 16 | Dentro de `@media (max-width: 575.98px)`: `width` y `height` de `.sem-carrusel__flecha` |
| Texto "Ver más →" | `carrusel.pt` | La línea con `sem-tarjeta__mas` |
| Texto "· avanza cada 5 s" | `carrusel.pt` | En el script, la línea `ayuda.textContent = …` (el número sale solo de `data-intervalo`) |
| Largo de la descripción (160 caracteres) | `carrusel.py` | `if len(descripcion) > 160` y `descripcion[:157]` |
| Nombre de la etiqueta de cada tipo ("Página", "Anuncio"…) | `carrusel.py` | El diccionario `TIPOS` |
| Orden de las tarjetas | `carrusel.py` | `sort_on="getObjPositionInParent"` es el orden de la carpeta (se cambia arrastrando en **Contenidos**). Para el más reciente primero: `sort_on="effective", sort_order="descending"` |
| Iconos | `carrusel.py` | El diccionario `ICONOS` (SVG) |

### 1. configure.zcml (líneas agregadas)

En la etiqueta `<configure>` del inicio se agregó `xmlns:browser="http://namespaces.zope.org/browser"`. Antes de `</configure>` se agregaron estas líneas:

```xml
<!-- Vista "Carrusel" para carpetas: tarjetas deslizables -->
<browser:page
    name="carrusel"
    for="plone.dexterity.interfaces.IDexterityContainer"
    class=".carrusel.CarruselView"
    template="carrusel.pt"
    permission="zope2.View"
    />

<browser:menuItem
    for="plone.dexterity.interfaces.IDexterityContainer"
    menu="plone_displayviews"
    title="Carrusel"
    action="carrusel"
    description="Contenido de la carpeta en tarjetas deslizables"
    />
```

Para que "Carrusel" aparezca en el menú Mostrar, además tiene que estar en las vistas permitidas del tipo Carpeta. `cargar_demo.py` lo agrega solo. Para hacerlo a mano: **Configuración del sitio → Tipos de contenido → Carpeta → Vistas disponibles**, marca `carrusel` y guarda.

### 2. carrusel.py (archivo nuevo)

```python
# -*- coding: utf-8 -*-
"""Vista "Carrusel": muestra el contenido de una carpeta como tarjetas deslizables.

Se registra en configure.zcml con el nombre "carrusel" y aparece en el menú
Mostrar de cualquier carpeta. Plantilla: carrusel.pt. Estilos: sección 16 de
theme/css/sem132.css.
"""
from plone import api
from Products.Five.browser import BrowserView

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

# tipo de Plone -> (texto de la etiqueta, clase CSS)
TIPOS = {
    "Document": ("Página", "pagina"),
    "News Item": ("Anuncio", "anuncio"),
    "Event": ("Evento", "evento"),
    "Folder": ("Sección", "carpeta"),
    "File": ("Archivo", "archivo"),
    "Image": ("Imagen", "imagen"),
    "Link": ("Enlace", "enlace"),
    "Collection": ("Colección", "coleccion"),
}

# Iconos SVG sencillos (trazo blanco) por tipo de tarjeta
_SVG = ('<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>')
ICONOS = {
    "pagina": _SVG % '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
    "anuncio": _SVG % '<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1z"/><path d="M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12"/>',
    "evento": _SVG % '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
    "carpeta": _SVG % '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "archivo": _SVG % '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
    "imagen": _SVG % '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-8 9"/>',
    "enlace": _SVG % '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "coleccion": _SVG % '<path d="M4 6h16M4 12h16M4 18h10"/>',
}


def _fecha(valor, con_hora=False):
    """Convierte un DateTime o datetime de Plone en texto: '15 de diciembre de 2026, 09:00'."""
    if not valor:
        return ""
    if hasattr(valor, "asdatetime"):  # DateTime de Zope
        valor = valor.asdatetime()
    if valor.year < 1900:  # fecha vacía de Plone
        return ""
    texto = "%d de %s de %d" % (valor.day, MESES[valor.month - 1], valor.year)
    if con_hora:
        texto += ", %02d:%02d" % (valor.hour, valor.minute)
    return texto


class CarruselView(BrowserView):

    def tarjetas(self):
        resultado = []
        brains = api.content.find(context=self.context, depth=1,
                                  sort_on="getObjPositionInParent")
        for b in brains:
            etiqueta, tipo = TIPOS.get(b.portal_type, (b.Type, "pagina"))
            if tipo == "evento":
                fecha = _fecha(b.start, con_hora=True)
            elif tipo == "anuncio":
                fecha = _fecha(b.effective)
            else:
                fecha = ""
            descripcion = b.Description or ""
            if len(descripcion) > 160:
                descripcion = descripcion[:157].rsplit(" ", 1)[0] + "…"
            resultado.append({
                "url": b.getURL(),
                "titulo": b.Title,
                "descripcion": descripcion,
                "etiqueta": etiqueta,
                "tipo": tipo,
                "icono": ICONOS.get(tipo, ICONOS["pagina"]),
                "fecha": fecha,
            })
        return resultado
```

### 3. carrusel.pt (archivo nuevo)

Usa la plantilla general de Plone (`main_template`), así que el carrusel sale con el encabezado, el menú y el banner del tema. El script del final hace esto:

- Avanza una tarjeta cada 5 segundos y, después de la última, vuelve a la primera.
- Se detiene mientras el mouse está encima, al tocarlo en el celular, cuando tiene el foco del teclado, cuando la pestaña no está visible y con el botón de pausa (que cambia a ▶ para reanudar).
- Las flechas, los puntos y las flechas del teclado lo mueven a mano; después de un cambio manual vuelve a esperar 5 segundos completos.
- Actualiza el contador "1 de 5" y el punto activo.

```html
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:metal="http://xml.zope.org/namespaces/metal"
      xmlns:tal="http://xml.zope.org/namespaces/tal"
      xmlns:i18n="http://xml.zope.org/namespaces/i18n"
      lang="es"
      metal:use-macro="context/@@main_template/macros/master"
      i18n:domain="plone">
<body>
<metal:content-core fill-slot="content-core">
<metal:block define-macro="content-core">

  <!-- Vista "Carrusel" (sem132theme/carrusel.pt): una tarjeta a la vez con
       las páginas, anuncios y eventos de la carpeta.
       data-intervalo = milisegundos entre cambios automáticos (5000 = 5 s).
       Pon data-intervalo="0" para quitar el movimiento automático. -->
  <section class="sem-carrusel" data-sem-carrusel="" data-intervalo="5000"
           tal:define="tarjetas view/tarjetas"
           aria-roledescription="carrusel"
           aria-label="Contenido de la unidad">

    <div class="sem-carrusel__barra" tal:condition="tarjetas">
      <p class="sem-carrusel__conteo">
        <span class="sem-carrusel__actual">1</span> de
        <span tal:content="python: len(tarjetas)">5</span>
        <span class="sem-carrusel__ayuda"></span>
      </p>
      <div class="sem-carrusel__flechas">
        <button type="button" class="sem-carrusel__flecha" data-dir="-1" aria-label="Anterior">&#8249;</button>
        <button type="button" class="sem-carrusel__flecha sem-carrusel__pausa" aria-label="Pausar">&#10074;&#10074;</button>
        <button type="button" class="sem-carrusel__flecha" data-dir="1" aria-label="Siguiente">&#8250;</button>
      </div>
    </div>

    <ul class="sem-carrusel__pista" tabindex="0" tal:condition="tarjetas">
      <li class="sem-tarjeta" tal:repeat="t tarjetas"
          tal:attributes="class string:sem-tarjeta sem-tarjeta--${t/tipo}">
        <a class="sem-tarjeta__enlace" tal:attributes="href t/url">
          <span class="sem-tarjeta__banda">
            <span class="sem-tarjeta__icono" tal:content="structure t/icono"></span>
            <span class="sem-tarjeta__tipo" tal:content="t/etiqueta">Página</span>
          </span>
          <span class="sem-tarjeta__cuerpo">
            <span class="sem-tarjeta__fecha" tal:condition="t/fecha" tal:content="t/fecha">fecha</span>
            <span class="sem-tarjeta__titulo" tal:content="t/titulo">Título</span>
            <span class="sem-tarjeta__desc" tal:content="t/descripcion">Descripción</span>
            <span class="sem-tarjeta__mas">Ver más &#8594;</span>
          </span>
        </a>
      </li>
    </ul>

    <div class="sem-carrusel__puntos" tal:condition="tarjetas">
      <button type="button" class="sem-carrusel__punto" tal:repeat="t tarjetas"
              tal:attributes="aria-label string:Ir a ${t/titulo}"></button>
    </div>

    <p class="sem-carrusel__vacio" tal:condition="not:tarjetas">
      Esta carpeta todavía no tiene contenido.
    </p>
  </section>

  <script>
  (function () {
    document.querySelectorAll('[data-sem-carrusel]').forEach(function (c) {
      var pista = c.querySelector('.sem-carrusel__pista');
      if (!pista) { return; }
      var tarjetas = pista.querySelectorAll('.sem-tarjeta');
      var puntos = c.querySelectorAll('.sem-carrusel__punto');
      var actual = c.querySelector('.sem-carrusel__actual');
      var pausa = c.querySelector('.sem-carrusel__pausa');
      var intervalo = Number(c.getAttribute('data-intervalo')) || 0;
      var total = tarjetas.length;
      var reloj = null;
      var pausadoPorUsuario = false;

      function paso() {
        return tarjetas.length ? tarjetas[0].getBoundingClientRect().width + 16 : 300;
      }
      function indice() {
        return Math.min(total - 1, Math.max(0, Math.round(pista.scrollLeft / paso())));
      }
      function ir(i) {
        i = (i + total) % total;            // después de la última vuelve a la primera
        pista.scrollTo({ left: i * paso(), behavior: 'smooth' });
      }
      function actualizar() {
        var i = indice();
        puntos.forEach(function (p, n) {
          p.classList.toggle('activo', n === i);
          p.setAttribute('aria-current', n === i ? 'true' : 'false');
        });
        if (actual) { actual.textContent = i + 1; }
      }

      // --- movimiento automático ---
      function detener() { if (reloj) { clearInterval(reloj); reloj = null; } }
      function iniciar() {
        detener();
        if (intervalo > 0 && total > 1 && !pausadoPorUsuario) {
          reloj = setInterval(function () { ir(indice() + 1); }, intervalo);
        }
      }
      function reiniciar() { if (reloj) { iniciar(); } }   // tras un cambio manual, espera otros 5 s

      // --- controles manuales ---
      c.querySelectorAll('[data-dir]').forEach(function (b) {
        b.addEventListener('click', function () {
          ir(indice() + Number(b.getAttribute('data-dir')));
          reiniciar();
        });
      });
      puntos.forEach(function (p, n) {
        p.addEventListener('click', function () { ir(n); reiniciar(); });
      });
      pista.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight') { e.preventDefault(); ir(indice() + 1); reiniciar(); }
        if (e.key === 'ArrowLeft') { e.preventDefault(); ir(indice() - 1); reiniciar(); }
      });
      var ayuda = c.querySelector('.sem-carrusel__ayuda');
      if (ayuda && intervalo > 0 && total > 1) {
        ayuda.textContent = '· avanza cada ' + Math.round(intervalo / 1000) + ' s';
      }
      if (pausa) {
        if (!intervalo || total < 2) { pausa.hidden = true; }
        pausa.addEventListener('click', function () {
          pausadoPorUsuario = !pausadoPorUsuario;
          pausa.innerHTML = pausadoPorUsuario ? '&#9654;' : '&#10074;&#10074;';
          pausa.setAttribute('aria-label', pausadoPorUsuario ? 'Reanudar' : 'Pausar');
          c.classList.toggle('sem-carrusel--pausado', pausadoPorUsuario);
          if (pausadoPorUsuario) { detener(); } else { iniciar(); }
        });
      }

      // Se detiene mientras el mouse está encima, al tocarlo en el celular
      // o cuando tiene el foco del teclado; luego sigue solo.
      c.addEventListener('mouseenter', detener);
      c.addEventListener('mouseleave', iniciar);
      c.addEventListener('focusin', detener);
      c.addEventListener('focusout', function (e) {
        if (!c.contains(e.relatedTarget)) { iniciar(); }
      });
      pista.addEventListener('touchstart', detener, { passive: true });
      pista.addEventListener('touchend', function () { setTimeout(iniciar, 100); }, { passive: true });
      document.addEventListener('visibilitychange', function () {
        if (document.hidden) { detener(); } else { iniciar(); }
      });

      pista.addEventListener('scroll', actualizar, { passive: true });
      window.addEventListener('resize', function () { ir(indice()); });
      actualizar();
      iniciar();
    });
  })();
  </script>

</metal:block>
</metal:content-core>
</body>
</html>
```

### 4. sem132.css: sección 16 (agregada al final)

La sección 16 está al final de `theme/css/sem132.css`, después de la sección 15. Usa las mismas variables del tema (`--sem-primario`, `--sem-acento`, `--sem-borde`, etc.), así que si cambias el color institucional en la sección 1, el carrusel cambia también.

Además, en la **sección 9 (Contenido principal)**, justo después de la regla `.documentFirstHeading`, se agregó esta regla. Sin ella, títulos con palabras largas como "UNIDAD DE INFRAESTRUCTURA, MANTENIMIENTO…" se salían de la pantalla en celulares de 320 px:

```css
/* Títulos con palabras largas: se parten en el celular en vez de salirse */
#content h1,
#content h2,
.documentFirstHeading {
  overflow-wrap: anywhere;
  hyphens: auto;
}
```

Sección 16 completa:

```css
/* ==========================================================================
   16. CARRUSEL POR UNIDAD (vista "carrusel" de las carpetas)
   --------------------------------------------------------------------------
   Lo genera la plantilla carrusel.pt del paquete. Cada elemento de la carpeta
   es una tarjeta; la franja de color depende del tipo (--sem-tarjeta-color).
   Se ve UNA tarjeta a la vez (--sem-tarjeta-ancho: 100%) y avanza sola cada
   5 s (el tiempo está en carrusel.pt, atributo data-intervalo).
   ========================================================================== */
.sem-carrusel {
  --sem-tarjeta-ancho: 100%;   /* 1 tarjeta visible. Para 2: calc(50% - 8px) */
  --sem-tarjeta-color: var(--sem-primario);
  margin-top: 0.5rem;
}

.sem-carrusel__barra {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  margin-bottom: 0.75rem;
}

.sem-carrusel__conteo {
  margin: 0;
  color: var(--sem-texto-suave);
  font-size: 0.9rem;
}

.sem-carrusel__flechas {
  display: flex;
  flex-shrink: 0;
  gap: 0.5rem;
}

.sem-carrusel__flecha {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 1px solid var(--sem-borde);
  background: var(--sem-superficie);
  color: var(--sem-primario);
  font-size: 1.6rem;
  line-height: 1;
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.06);
  transition: background-color 0.15s ease, color 0.15s ease;
}

.sem-carrusel__flecha:hover {
  background: var(--sem-primario);
  color: #ffffff;
}

/* La "pista" se desliza de lado y se detiene en cada tarjeta */
.sem-carrusel__pista {
  display: flex;
  gap: 16px;
  margin: 0;
  padding: 4px 4px 10px;
  list-style: none;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scroll-behavior: smooth;
  scrollbar-width: none;          /* sin barra de desplazamiento: hay flechas y puntos */
}

.sem-carrusel__pista::-webkit-scrollbar {
  display: none;
}

.sem-carrusel__pista:focus-visible {
  outline: 3px solid rgba(var(--sem-primario-rgb), 0.4);
  border-radius: var(--sem-radio);
}

.sem-tarjeta {
  flex: 0 0 var(--sem-tarjeta-ancho);
  scroll-snap-align: start;
  margin: 0;
}

.sem-tarjeta__enlace {
  display: flex;
  flex-direction: column;
  height: 100%;
  min-height: 220px;
  background: var(--sem-superficie);
  border: 1px solid var(--sem-borde);
  border-radius: var(--sem-radio);
  box-shadow: var(--sem-sombra);
  overflow: hidden;
  color: var(--sem-texto);
  text-decoration: none !important;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.sem-tarjeta__enlace:hover {
  transform: translateY(-3px);
  box-shadow: var(--sem-sombra-hover);
}

/* Franja superior de color con icono y tipo */
.sem-tarjeta__banda {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  padding: 1rem 1.1rem;
  background: linear-gradient(120deg, var(--sem-tarjeta-color), var(--sem-primario-oscuro));
  color: #ffffff;
}

.sem-tarjeta__tipo {
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.sem-tarjeta__cuerpo {
  display: flex;
  flex-direction: column;
  gap: 0.45rem;
  flex: 1;
  padding: 1rem 1.1rem 1.1rem;
}

.sem-tarjeta__fecha {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--sem-acento);
}

.sem-tarjeta__titulo {
  font-size: 1.05rem;
  font-weight: 700;
  line-height: 1.3;
}

.sem-tarjeta__desc {
  font-size: 0.9rem;
  color: var(--sem-texto-suave);
}

.sem-tarjeta__mas {
  margin-top: auto;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--sem-primario);
}

/* Color de la franja según el tipo de contenido */
.sem-tarjeta--pagina  { --sem-tarjeta-color: var(--sem-primario); }
.sem-tarjeta--anuncio { --sem-tarjeta-color: var(--sem-acento); }
.sem-tarjeta--evento  { --sem-tarjeta-color: #0e7490; }
.sem-tarjeta--carpeta { --sem-tarjeta-color: #475569; }
.sem-tarjeta--archivo,
.sem-tarjeta--enlace  { --sem-tarjeta-color: #6d28d9; }

/* Sombra corta: la pista recorta lo que sale de sus bordes */
.sem-carrusel .sem-tarjeta__enlace {
  box-shadow: 0 1px 4px rgba(15, 23, 42, 0.08);
}

.sem-carrusel .sem-tarjeta__enlace:hover {
  transform: none;
  border-color: rgba(var(--sem-primario-rgb), 0.45);
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.10);
}

/* Botón de pausa: un poco más pequeño que las flechas */
.sem-carrusel__pausa {
  font-size: 0.75rem;
  letter-spacing: -0.1em;
}

.sem-carrusel--pausado .sem-carrusel__pausa {
  background: var(--sem-primario);
  color: #ffffff;
}

/* Puntos indicadores (se puede hacer clic en cada uno) */
.sem-carrusel__puntos {
  display: flex;
  justify-content: center;
  gap: 6px;
  margin-top: 0.25rem;
}

.sem-carrusel__punto {
  width: 10px;
  height: 10px;
  padding: 0;
  border: 0;
  border-radius: 50%;
  background: var(--sem-borde);
  cursor: pointer;
  transition: background-color 0.2s ease, width 0.2s ease;
}

.sem-carrusel__punto:hover {
  background: rgba(var(--sem-primario-rgb), 0.5);
}

.sem-carrusel__punto.activo {
  width: 24px;
  border-radius: 4px;
  background: var(--sem-primario);
}

/* Celular: flechas y pausa un poco más pequeñas; también se desliza con el dedo */
@media (max-width: 575.98px) {
  .sem-carrusel__ayuda {
    display: none;   /* solo "1 de 5", para que no se parta en varias líneas */
  }

  .sem-carrusel__barra {
    gap: 0.5rem;
  }

  .sem-carrusel__flechas {
    gap: 0.35rem;
  }

  .sem-carrusel__flecha {
    width: 34px;
    height: 34px;
    font-size: 1.3rem;
  }

  .sem-carrusel__pausa {
    font-size: 0.65rem;
  }
}
```

## Borrar la demo y usar el carrusel en otras carpetas

### Usar el carrusel en cualquier carpeta (sin scripts)

1. Entra a la carpeta con sesión iniciada.
2. En la barra de edición, abre **Mostrar** y elige **Carrusel**.
3. Para volver a la vista anterior: **Mostrar → Vista de listado** (o la que tenía).

El carrusel muestra todo lo que esté **directamente dentro** de la carpeta, en el orden de **Contenidos**. Las subcarpetas también salen como tarjetas, con la etiqueta "Sección". En producción, cuando una unidad publique una página, anuncio o evento nuevo, aparece solo como otra tarjeta.

### Borrar el contenido de demostración

Borra solo lo que tiene la etiqueta **demo** (los 85 elementos). No toca las carpetas de unidad, la vista Carrusel ni el contenido que ustedes hayan creado. La página original de Gestión de Emergencias Médicas se queda dentro de su nueva carpeta. Haz respaldo antes, como en el paso 2 de la instalación.

```bash
cd ~/plone && pkill -f runwsgi; sleep 2
venv/bin/zconsole run instance/etc/zope.conf demo/borrar_demo.py 2>&1 | grep -v -i warn
nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &
```

```python
# -*- coding: utf-8 -*-
"""Borra todo el contenido de demostración (lo que tiene la etiqueta "demo").

Uso (con Plone DETENIDO):
    pkill -f runwsgi
    cd ~/plone && venv/bin/zconsole run instance/etc/zope.conf demo/borrar_demo.py
    nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &

No borra las carpetas de las unidades ni su vista Carrusel: solo los elementos
de ejemplo. Los elementos se mueven a la papelera solo si Plone la tiene; si no,
se eliminan definitivamente, así que respalda Data.fs antes si tienes dudas.
"""
import transaction
from AccessControl.SecurityManagement import newSecurityManager
from plone import api
from Testing.makerequest import makerequest
from zope.component.hooks import setSite

SITIO = "Plone_prueba132"

app = makerequest(app)  # noqa: F821
usuarios = app.acl_users.getUsers()
if usuarios:
    newSecurityManager(None, usuarios[0].__of__(app.acl_users))
setSite(app[SITIO])

brains = api.content.find(Subject="demo")
objetos = sorted((b.getObject() for b in brains), key=lambda o: -len(o.getPhysicalPath()))
for obj in objetos:
    print("borrando", "/".join(obj.getPhysicalPath()[2:]))
    api.content.delete(obj=obj, check_linkintegrity=False)
transaction.commit()
print("LISTO: %d elementos de demostración borrados." % len(objetos))
```

### Publicar las carpetas de unidad (opcional)

Las carpetas de unidad de tu sitio están en estado **Privado**. Por eso, sin iniciar sesión, Plone pide usuario y contraseña. Este script publica las secciones y las carpetas de unidad que sigan privadas. Las páginas que estén dentro conservan su estado. Hazlo solo cuando quieras que se vean sin sesión.

Para una sola carpeta también se puede hacer a mano: entra a la carpeta y elige **Estado → Publicar**.

```bash
cd ~/plone && pkill -f runwsgi; sleep 2
venv/bin/zconsole run instance/etc/zope.conf demo/publicar_unidades.py 2>&1 | grep -v -i warn
nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &
```

```python
# -*- coding: utf-8 -*-
"""Publica las secciones y las carpetas de unidad que sigan en estado Privado,
para que los visitantes sin sesión puedan ver el carrusel (opcional).

Uso (con Plone DETENIDO):
    pkill -f runwsgi
    cd ~/plone && venv/bin/zconsole run instance/etc/zope.conf demo/publicar_unidades.py
    nohup venv/bin/runwsgi instance/etc/zope.ini > plone.log 2>&1 &
"""
import transaction
from AccessControl.SecurityManagement import newSecurityManager
from plone import api
from Testing.makerequest import makerequest
from zope.component.hooks import setSite

SITIO = "Plone_prueba132"

app = makerequest(app)  # noqa: F821
usuarios = app.acl_users.getUsers()
if usuarios:
    newSecurityManager(None, usuarios[0].__of__(app.acl_users))
else:
    from AccessControl.SpecialUsers import system
    newSecurityManager(None, system)
sitio = app[SITIO]
setSite(sitio)

publicadas = 0
for seccion in sitio.objectValues():
    if getattr(seccion, "portal_type", "") != "Folder":
        continue
    for obj in [seccion] + list(seccion.objectValues()):
        if getattr(obj, "portal_type", "") != "Folder":
            continue
        if api.content.get_state(obj=obj, default="") == "private":
            api.content.transition(obj=obj, transition="publish")
            print("publicada:", "/".join(obj.getPhysicalPath()[2:]))
            publicadas += 1
transaction.commit()
print("LISTO: %d carpetas publicadas." % publicadas)
```

`publicar_unidades.py` ya está en el zip actualizado y también suelto en tu carpeta Descargas. Si ya descomprimiste el zip anterior, cópialo con `cp /media/sf_Downloads/publicar_unidades.py ~/plone/demo/`.

## Textos por unidad: Dirección del Sistema de Emergencias Médicas

Texto listo para copiar a mano en Plone o en otro documento (el mismo que genera exportar\_texto\_demo.py).

### Unidad de Proyectos y Cooperación

Descripción de la carpeta: Proyectos estratégicos y cooperación nacional e internacional para la atención prehospitalaria.

**1. Quiénes somos** (Página)

Objetivo: Planificar, formular y dar seguimiento a proyectos estratégicos y de cooperación con actores internos y externos, alineados con los objetivos del sector salud.

Funciones principales:

- Identificar cooperantes y fuentes de financiamiento nacionales e internacionales.
- Formular y presentar propuestas de proyectos estratégicos con el Ministerio de Salud.
- Gestionar la ejecución, el seguimiento y la evaluación de los proyectos.
- Documentar y presentar los resultados ante las instituciones cooperantes.
- Mantener relaciones de colaboración con organismos afines a la atención prehospitalaria.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-02): Nueva convocatoria de cooperación para equipamiento de ambulancias

Descripción: Las unidades pueden enviar sus necesidades de equipamiento hasta el 18 de diciembre.

Texto: La Unidad de Proyectos y Cooperación abre la recepción de necesidades de equipamiento para la próxima convocatoria de cooperación externa. Cada unidad debe enviar su ficha de necesidad con justificación técnica y costo estimado.

**3. Evento** (2026-12-16 09:00 a 12:00, Sala de reuniones, segundo nivel): Taller: formulación de proyectos con marco lógico

Descripción: Taller práctico para jefaturas y enlaces de planificación.

Texto: Se revisará cómo construir la matriz de marco lógico, los indicadores y el presupuesto de un proyecto de cooperación.

**4. Documentos y formularios** (Página)

- **Ficha de identificación de necesidades de proyecto**: Formulario para que las unidades propongan proyectos.
- **Cartera de proyectos 2026**: Listado de proyectos en ejecución y su avance.
- **Guía para informes a cooperantes**: Estructura y plazos de los informes de avance.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Proyectos y Cooperación
- Extensión: 1101 (ejemplo)
- Correo: proyectos@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad Jurídica

Descripción de la carpeta: Asesoría legal a la Dirección y a las unidades, contratos, convenios y normativa.

**1. Quiénes somos** (Página)

Objetivo: Gestionar, coordinar y fortalecer las estrategias jurídicas y aspectos legales necesarios para el funcionamiento de la Dirección, y dar soporte jurídico a reglamentos, manuales e instructivos.

Funciones principales:

- Asesorar a la Dirección y a las unidades en la toma de decisiones jurídicas y administrativas.
- Asesorar a la Unidad de Compras Públicas conforme a la Ley de Compras Públicas.
- Elaborar y revisar contratos, convenios y arrendamientos.
- Dar soporte jurídico para reglamentos, manuales e instructivos.
- Acompañar los procesos administrativos sancionatorios en su parte legal.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-01): Plazo para enviar convenios a revisión antes del cierre de año

Descripción: Los convenios que deban firmarse en diciembre se reciben hasta el día 12.

Texto: Para garantizar su revisión legal antes del cierre del ejercicio, la Unidad Jurídica recibirá los borradores de convenios y contratos hasta el 12 de diciembre.

**3. Evento** (2026-12-17 14:00 a 15:30, Auditorio SEM): Charla: responsabilidades legales en la atención prehospitalaria

Descripción: Dirigida a personal operativo y jefaturas.

Texto: Se abordarán el consentimiento informado, el registro clínico y la cadena de custodia en la atención prehospitalaria.

**4. Documentos y formularios** (Página)

- **Solicitud de revisión legal**: Formulario para pedir revisión de documentos.
- **Modelo de convenio de cooperación interinstitucional**: Plantilla base aprobada.
- **Lineamientos para contratos de arrendamiento**: Requisitos y documentos necesarios.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad Jurídica
- Extensión: 1102 (ejemplo)
- Correo: juridica@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Calidad

Descripción de la carpeta: Monitoreo, auditoría y mejora continua de la atención prehospitalaria.

**1. Quiénes somos** (Página)

Objetivo: Gestionar, fortalecer y supervisar la calidad y la mejora continua de la atención en emergencias médicas prehospitalarias mediante herramientas de monitoreo, evaluación, auditoría y análisis de desempeño.

Funciones principales:

- Diseñar y aplicar instrumentos para evaluar la calidad operativa.
- Elaborar e implementar planes de auditoría de calidad operativa.
- Contribuir a integrar y actualizar documentos técnicos y normativos.
- Dar seguimiento a las acciones de mejora hasta su cierre documentado.
- Reportar periódicamente resultados de auditoría y planes de acción.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-11-27): Resultados de la auditoría de calidad del tercer trimestre

Descripción: Ya está disponible el informe con hallazgos y planes de acción por base operativa.

Texto: La Unidad de Calidad publica el informe de auditoría del tercer trimestre. Cada jefatura debe revisar los hallazgos de su área y enviar su plan de acción en un plazo de 15 días hábiles.

**3. Evento** (2026-12-18 10:00 a 12:00, Sala de reuniones, primer nivel): Comité de calidad: revisión de indicadores de diciembre

Descripción: Reunión mensual del comité de calidad.

Texto: Revisión de tiempos de respuesta, cumplimiento de protocolos y avance de planes de acción.

**4. Documentos y formularios** (Página)

- **Instrumento de evaluación de calidad operativa**: Lista de verificación para supervisiones.
- **Plan de auditoría de calidad 2027**: Calendario de auditorías por base.
- **Formato de plan de acción**: Plantilla para responder a hallazgos.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Calidad
- Extensión: 1103 (ejemplo)
- Correo: calidad@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Cumplimiento

Descripción de la carpeta: Sistema de Gestión Antisoborno y transparencia en las compras públicas.

**1. Quiénes somos** (Página)

Objetivo: Prevenir, detectar y gestionar los riesgos de soborno dentro de la Dirección, asegurando que las compras públicas se realicen de forma transparente, ética y conforme a la Ley de Compras Públicas.

Funciones principales:

- Monitorear el cumplimiento legal y técnico en materia de compras públicas.
- Informar hallazgos del ciclo de compras a la DINAC y al titular de la Dirección.
- Participar en el diseño y mantenimiento del Sistema de Gestión Antisoborno (SGAS).
- Gestionar las denuncias relacionadas con el SGAS.
- Fomentar la cultura de cumplimiento mediante capacitación del personal.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-03): Recordatorio: declaración de conflicto de interés

Descripción: El personal que participa en compras debe actualizar su declaración antes del 20 de diciembre.

Texto: Como parte del Sistema de Gestión Antisoborno, todo el personal que interviene en procesos de compra debe actualizar su declaración de conflicto de interés.

**3. Evento** (2026-12-14 09:00 a 11:00, Auditorio SEM): Capacitación: prácticas antisoborno en compras públicas

Descripción: Sesión obligatoria para comités de evaluación de ofertas.

Texto: Se repasarán las señales de alerta, el canal de denuncias y las responsabilidades de cada actor del ciclo de compras.

**4. Documentos y formularios** (Página)

- **Política antisoborno de la Dirección**: Compromisos y alcance del SGAS.
- **Formulario de declaración de conflicto de interés**: Para personal de compras y evaluación.
- **Procedimiento de denuncias**: Cómo y dónde presentar una denuncia.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Cumplimiento
- Extensión: 1104 (ejemplo)
- Correo: cumplimiento@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Planificación y Sistema de Gestión

Descripción de la carpeta: Planificación estratégica y operativa, Plan Anual Operativo y gestión por procesos.

**1. Quiénes somos** (Página)

Objetivo: Planificar, formular y dar seguimiento a las líneas estratégicas para cumplir los objetivos institucionales, y monitorear y evaluar el sistema de gestión con base en la normativa vigente.

Funciones principales:

- Monitorear y evaluar la ejecución de los planes estratégicos y operativos.
- Elaborar y dar seguimiento al Plan Anual Operativo (PAO) de la Dirección.
- Asesorar a gerencias y unidades en la gestión por procesos.
- Coordinar el seguimiento, la implementación y la mejora de los procesos.
- Elaborar informes institucionales de cumplimiento de objetivos.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-11-30): Formulación del Plan Anual Operativo 2027

Descripción: Cada unidad debe cargar su PAO 2027 en la plantilla institucional antes del 15 de diciembre.

Texto: La Unidad de Planificación habilitó la plantilla del PAO 2027. Se brindará acompañamiento a las unidades que lo soliciten.

**3. Evento** (2026-12-10 13:30 a 15:30, Sala de capacitación): Asesoría grupal para el llenado del PAO 2027

Descripción: Sesión de dudas para enlaces de planificación.

Texto: Se resolverán dudas sobre metas, indicadores y vinculación con el plan estratégico.

**4. Documentos y formularios** (Página)

- **Plantilla del Plan Anual Operativo 2027**: Formato oficial de la Dirección.
- **Mapa de procesos institucional**: Macroprocesos y responsables.
- **Informe de seguimiento del PAO, tercer trimestre**: Avance por unidad.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Planificación y Sistema de Gestión
- Extensión: 1105 (ejemplo)
- Correo: planificacion@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Auditoría Interna

Descripción de la carpeta: Evaluación y seguimiento del control interno de la institución.

**1. Quiénes somos** (Página)

Objetivo: Evaluar y dar seguimiento al control interno de la Dirección. Según el manual, esta unidad se coordina con el Nivel Superior para su organización y funcionamiento (texto de ejemplo: el manual no detalla sus funciones).

Funciones principales:

- Ejecutar el plan anual de auditoría interna.
- Evaluar el sistema de control interno de las unidades.
- Dar seguimiento a las recomendaciones de auditorías internas y externas.
- Informar resultados a la Dirección.

*Texto de ejemplo: el manual no detalla esta unidad.*

**2. Anuncio** (Noticia, 2026-12-04): Seguimiento de recomendaciones pendientes

Descripción: Las unidades con recomendaciones abiertas deben enviar evidencias antes del 19 de diciembre.

Texto: La Unidad de Auditoría Interna solicita a las unidades con recomendaciones pendientes enviar las evidencias de cumplimiento para su cierre.

**3. Evento** (2026-12-11 10:00 a 11:00, Despacho de la Dirección): Reunión de cierre de auditoría al fondo circulante

Descripción: Presentación de resultados a la UFI y a la Gerencia Administrativa.

Texto: Se presentarán los hallazgos y se acordarán las acciones correctivas.

**4. Documentos y formularios** (Página)

- **Plan anual de auditoría interna 2027**: Áreas y calendario de auditorías.
- **Matriz de seguimiento de recomendaciones**: Estado de cada recomendación.
- **Guía para responder a auditorías**: Cómo preparar evidencias.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Auditoría Interna
- Extensión: 1106 (ejemplo)
- Correo: auditoria@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

## Textos por unidad: Gerencia Médica

Texto listo para copiar a mano en Plone o en otro documento (el mismo que genera exportar\_texto\_demo.py).

### Unidad de Gestión de Emergencias Médicas

Descripción de la carpeta: Centro Coordinador del SEM (CCSEM): llamadas, despacho y coordinación de la atención prehospitalaria.

**1. Quiénes somos** (Página)

Objetivo: Organizar, dirigir y controlar las funciones del Centro Coordinador del Sistema de Emergencias Médicas, gestionando con los actores clave la atención oportuna de las emergencias.

Funciones principales:

- Gestionar de forma adecuada y oportuna las llamadas y asistencias de emergencia.
- Coordinar con instituciones del Estado y ONG autorizadas la atención prehospitalaria.
- Monitorear la atención en el CCSEM mediante un plan de supervisión y evaluación.
- Coordinar la cobertura de eventos nacionales con ambulancias y equipos del SEM.
- Proponer mejoras al sistema informático SISEM junto con la DTIC del MINSAL.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-05): Nuevo protocolo de clasificación de llamadas en el CCSEM

Descripción: Desde el 15 de diciembre se aplica la versión 2 del protocolo de clasificación.

Texto: El CCSEM actualizó el protocolo de clasificación de llamadas por prioridad. Todo el personal de teleoperación debe completar la lectura y el cuestionario antes de su próximo turno.

**3. Evento** (2026-12-19 08:00 a 12:00, Centro Coordinador (CCSEM)): Simulacro de alta demanda de llamadas

Descripción: Ejercicio para el personal del CCSEM.

Texto: Se simulará un incremento de llamadas por un evento con múltiples víctimas para evaluar tiempos de respuesta y coordinación.

**4. Documentos y formularios** (Página)

- **Protocolo de clasificación de llamadas v2**: Prioridades y preguntas clave.
- **Directorio de hospitales receptores**: Capacidad resolutiva y contactos.
- **Informe mensual de llamadas atendidas**: Indicadores del CCSEM.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Gestión de Emergencias Médicas
- Extensión: 1201 (ejemplo)
- Correo: ccsem@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad Operativa de Emergencias Médicas

Descripción de la carpeta: Bases operativas, emergencias aéreas y acuáticas: ambulancias, helicóptero y lanchas.

**1. Quiénes somos** (Página)

Objetivo: Organizar, dirigir y controlar las funciones operativas de emergencias médicas, en coordinación con los actores intersectoriales, a través de sus áreas de Bases Operativas, Emergencias Médicas Aéreas y Emergencias Médicas Acuáticas.

Funciones principales:

- Dar seguimiento al paciente atendido para reducir la morbimortalidad.
- Coordinar con emergencias hospitalarias y UCI la continuidad de la atención.
- Coordinar el transporte secundario de pacientes críticos por vía terrestre, aérea y marítima.
- Mantener en condiciones adecuadas el personal, ambulancias, helicóptero y lanchas.
- Controlar inventarios de insumos y repuestos y gestionar el equipo biomédico.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-06): Plan de cobertura para las fiestas de fin de año

Descripción: Distribución reforzada de ambulancias del 20 de diciembre al 2 de enero.

Texto: Durante las fiestas de fin de año se reforzará la presencia de ambulancias en puntos de alta afluencia y se mantendrá disponible el servicio aéreo y acuático.

**3. Evento** (2026-12-12 07:00 a 11:00, Helipuerto (lugar de ejemplo)): Simulacro de traslado aéreo de paciente neonatal

Descripción: Ejercicio conjunto del Área de Emergencias Aéreas y la Base Operativa central.

Texto: Se practicará el protocolo de traslado interhospitalario de neonato crítico con ventilación mecánica.

**4. Documentos y formularios** (Página)

- **Rol de turnos de bases operativas, diciembre**: Asignación por base.
- **Protocolo de traslado de pacientes críticos**: Terrestre, aéreo y acuático.
- **Lista de verificación diaria de ambulancia**: Equipo, insumos y vehículo.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad Operativa de Emergencias Médicas
- Extensión: 1202 (ejemplo)
- Correo: operaciones@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Formación Continua

Descripción de la carpeta: Plan Nacional de Capacitaciones en emergencias médicas, para el personal y la comunidad.

**1. Quiénes somos** (Página)

Objetivo: Planificar, gestionar y ejecutar la formación prehospitalaria del Sistema de Emergencias Médicas con enfoque comunitario, para especializar y fortalecer al personal que brinda asistencia.

Funciones principales:

- Ejecutar el Plan de Capacitación en Emergencias Médicas.
- Impulsar especialidades y carreras técnicas en emergencias con instituciones formadoras.
- Ajustar los programas de capacitación según las estadísticas de morbimortalidad.
- Informar periódicamente las capacitaciones realizadas.
- Gestionar el material didáctico de las capacitaciones.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-11-29): Inscripciones abiertas: soporte vital básico para la comunidad

Descripción: Curso gratuito para promotores de salud del Primer Nivel de Atención.

Texto: La Unidad de Formación Continua abre inscripciones para el curso de soporte vital básico dirigido a promotores de salud. Cupos limitados por región.

**3. Evento** (2026-12-15 08:00 a 16:00, Sala de simulación): Curso de recertificación en reanimación cardiopulmonar

Descripción: Para personal de ambulancias con certificación por vencer.

Texto: Curso teórico-práctico de 8 horas con evaluación final.

**4. Documentos y formularios** (Página)

- **Plan Nacional de Capacitaciones 2027**: Cursos, fechas y público objetivo.
- **Formulario de inscripción a cursos**: Para personal institucional.
- **Informe de capacitaciones, segundo semestre**: Participantes y resultados.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Formación Continua
- Extensión: 1203 (ejemplo)
- Correo: formacion@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Gestión Sanitaria

Descripción de la carpeta: Cadena de suministro de medicamentos y dispositivos médicos para las bases operativas.

**1. Quiénes somos** (Página)

Objetivo: Gestionar, dirigir y coordinar la cadena de suministros de productos sanitarios, garantizando su adquisición, almacenamiento, control y distribución oportuna a las bases operativas.

Funciones principales:

- Planificar la logística y el abastecimiento de productos sanitarios.
- Monitorear las Buenas Prácticas y el marco normativo de productos sanitarios.
- Monitorear la custodia de estupefacientes y psicotrópicos.
- Dar seguimiento al suministro continuo y al vencimiento de productos.
- Gestionar la distribución de productos sanitarios a la institución.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-01): Calendario de abastecimiento a bases operativas, diciembre

Descripción: Las bases deben enviar su requerimiento de insumos cada lunes antes de las 10:00 a.m.

Texto: Se publica el calendario de entregas de medicamentos e insumos a las bases operativas para diciembre.

**3. Evento** (2026-12-22 08:00 a 12:00, Bodega central): Inventario de medicamentos controlados

Descripción: Conteo físico trimestral en bodega central.

Texto: Se realizará el inventario físico de medicamentos controlados con la presencia de las jefaturas responsables.

**4. Documentos y formularios** (Página)

- **Cuadro básico de medicamentos prehospitalarios**: Listado vigente.
- **Formato de requerimiento de insumos**: Para bases operativas.
- **Procedimiento de custodia de medicamentos controlados**: Registro y responsables.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Gestión Sanitaria
- Extensión: 1204 (ejemplo)
- Correo: sanitaria@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

## Textos por unidad: Gerencia Administrativa

Texto listo para copiar a mano en Plone o en otro documento (el mismo que genera exportar\_texto\_demo.py).

### Unidad Financiera Institucional (UFI)

Descripción de la carpeta: Presupuesto, tesorería y contabilidad gubernamental de la Dirección.

**1. Quiénes somos** (Página)

Objetivo: Planificar, coordinar y supervisar la gestión financiera institucional a través del ciclo presupuestario, con las Áreas de Presupuesto, Tesorería y Contabilidad Gubernamental.

Funciones principales:

- Elaborar el proyecto de presupuesto anual de la institución.
- Coordinar presupuesto, tesorería y contabilidad conforme al SAFI.
- Gestionar y administrar los recursos financieros asignados.
- Participar con la UCP en la programación anual de compras.
- Generar informes financieros para las autoridades y el Ministerio de Hacienda.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-02): Cierre del ejercicio fiscal 2026: fechas límite

Descripción: Las solicitudes de pago se reciben hasta el 16 de diciembre.

Texto: Para el cierre del ejercicio fiscal, la UFI recibirá solicitudes de pago y documentación de respaldo hasta el 16 de diciembre.

**3. Evento** (2026-12-09 14:00 a 15:30, Sala de reuniones, segundo nivel): Reunión de seguimiento a la ejecución presupuestaria

Descripción: Con gerencias y jefaturas de unidad.

Texto: Se presentará la ejecución presupuestaria al cierre de noviembre y las proyecciones de cierre.

**4. Documentos y formularios** (Página)

- **Informe de ejecución presupuestaria, noviembre 2026**: Por rubro y unidad.
- **Calendario de cierre fiscal 2026**: Fechas por tipo de trámite.
- **Formulario de solicitud de pago**: Con lista de documentos requeridos.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad Financiera Institucional (UFI)
- Extensión: 1301 (ejemplo)
- Correo: ufi@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Compras Públicas

Descripción de la carpeta: Planificación y ejecución de las compras de obras, bienes, servicios y consultorías.

**1. Quiénes somos** (Página)

Objetivo: Planificar, coordinar y controlar la gestión eficiente de las compras de obras, bienes, servicios y consultorías, según el marco legal y presupuestario vigente.

Funciones principales:

- Ejecutar los procesos de contratación de la Ley de Compras Públicas.
- Elaborar con la UFI la Planificación Anual de Compras (PAC).
- Mantener actualizado COMPRASAL y el banco de ofertantes.
- Recibir y abrir ofertas y levantar las actas respectivas.
- Informar trimestralmente las contrataciones realizadas.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-11-28): Planificación Anual de Compras 2027

Descripción: Las unidades deben enviar sus requerimientos de compra para 2027 antes del 18 de diciembre.

Texto: La UCP recibe los requerimientos de obras, bienes y servicios para integrar la PAC 2027. Use el formato oficial y adjunte las especificaciones técnicas.

**3. Evento** (2026-12-11 10:00 a 11:00, Sala de reuniones, primer nivel): Apertura de ofertas: suministro de oxígeno medicinal

Descripción: Acto público de apertura de ofertas.

Texto: Se realizará la apertura de ofertas del proceso de suministro de oxígeno medicinal para bases operativas (proceso de ejemplo).

**4. Documentos y formularios** (Página)

- **Formato de requerimiento de compra**: Con especificaciones técnicas.
- **Planificación Anual de Compras 2026**: Procesos y estado.
- **Guía rápida del ciclo de compras**: Pasos y responsables.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Compras Públicas
- Extensión: 1302 (ejemplo)
- Correo: compras@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Recursos Humanos

Descripción de la carpeta: Reclutamiento, contratación, desempeño, permisos y bienestar del personal.

**1. Quiénes somos** (Página)

Objetivo: Planificar, organizar y ejecutar los procesos de administración del recurso humano, aplicando correctamente las normas y procedimientos, para contar con una fuerza laboral calificada.

Funciones principales:

- Gestionar reclutamiento, selección, contratación, inducción y desempeño.
- Mantener el registro y control actualizado del personal.
- Registrar ascensos, traslados, licencias, permisos e incapacidades.
- Realizar con las jefaturas la evaluación semestral del personal.
- Supervisar el control de asistencia del personal.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-01): Evaluación del desempeño del segundo semestre

Descripción: Las jefaturas deben completar las evaluaciones antes del 19 de diciembre.

Texto: Recursos Humanos habilitó los formatos de evaluación del desempeño del segundo semestre. Las jefaturas deben socializar el resultado con cada colaborador.

**3. Evento** (2026-12-18 13:00 a 16:00, Instalaciones centrales): Jornada de bienestar laboral

Descripción: Actividades de salud y convivencia para el personal.

Texto: Habrá toma de presión arterial, charlas de manejo del estrés y actividades recreativas.

**4. Documentos y formularios** (Página)

- **Formulario de solicitud de permiso**: Permisos personales y por enfermedad.
- **Formato de evaluación del desempeño**: Segundo semestre 2026.
- **Reglamento interno de trabajo**: Derechos y obligaciones del personal.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Recursos Humanos
- Extensión: 1303 (ejemplo)
- Correo: rrhh@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Informática

Descripción de la carpeta: Soporte técnico, sistemas institucionales y equipos informáticos.

**1. Quiénes somos** (Página)

Objetivo: Gestionar el soporte técnico, los sistemas y la infraestructura informática de la Dirección. Según el manual, esta unidad se coordina con el Nivel Superior para su organización y funcionamiento (texto de ejemplo: el manual no detalla sus funciones).

Funciones principales:

- Brindar soporte técnico a usuarios y equipos.
- Administrar los sistemas institucionales en coordinación con la DTIC del MINSAL.
- Velar por el respaldo y la seguridad de la información.
- Mantener la intranet y las herramientas de trabajo en línea.

*Texto de ejemplo: el manual no detalla esta unidad.*

**2. Anuncio** (Noticia, 2026-12-07): Nueva Intranet SEM 132 en fase de pruebas

Descripción: Esta intranet reúne documentos, avisos y accesos de todas las unidades.

Texto: La Unidad de Informática presenta la nueva intranet institucional. Durante la fase de pruebas puede enviar sus comentarios al correo de la unidad.

**3. Evento** (2026-12-13 22:00 a 02:00, Centro de datos): Mantenimiento programado de servidores

Descripción: Algunos sistemas no estarán disponibles durante la ventana de mantenimiento.

Texto: Se actualizarán servidores y respaldos. El CCSEM y los sistemas operativos críticos no se verán afectados.

**4. Documentos y formularios** (Página)

- **Solicitud de soporte técnico**: Cómo reportar una falla.
- **Política de uso de equipos y correo institucional**: Normas para el personal.
- **Guía de uso de la intranet**: Cómo publicar en su unidad.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Informática
- Extensión: 1304 (ejemplo)
- Correo: informatica@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Infraestructura, Mantenimiento y Servicios Generales

Descripción de la carpeta: Proyectos de infraestructura, mantenimiento de instalaciones, servicios generales y activo fijo.

**1. Quiénes somos** (Página)

Objetivo: Diseñar, planificar y coordinar los proyectos de infraestructura y mantenimiento de las instalaciones, el abastecimiento de insumos generales y la administración del activo fijo institucional.

Funciones principales:

- Gestionar proyectos de inversión y mantenimiento de infraestructura.
- Planificar el mantenimiento preventivo de instalaciones y mobiliario.
- Atender necesidades de mantenimiento correctivo.
- Administrar el abastecimiento de insumos de limpieza y mantenimiento.
- Administrar el inventario de activo fijo.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-04): Inventario anual de activo fijo

Descripción: Entre el 14 y el 18 de diciembre se verificarán los bienes de todas las áreas.

Texto: El equipo de activo fijo visitará cada área para verificar los bienes asignados. Tenga a mano su listado de bienes.

**3. Evento** (2026-12-20 06:00 a 10:00, Oficinas administrativas): Mantenimiento preventivo del sistema eléctrico

Descripción: Corte programado de energía en oficinas administrativas.

Texto: El área operativa y el CCSEM tendrán respaldo de planta eléctrica.

**4. Documentos y formularios** (Página)

- **Solicitud de mantenimiento correctivo**: Reporte de fallas en instalaciones.
- **Plan de mantenimiento preventivo 2027**: Calendario por instalación.
- **Formato de traslado de activo fijo**: Para mover bienes entre áreas.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Infraestructura, Mantenimiento y Servicios Generales
- Extensión: 1305 (ejemplo)
- Correo: infraestructura@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Conservación y Mantenimiento de Flota

Descripción de la carpeta: Disponibilidad, mantenimiento y combustible de ambulancias y vehículos administrativos.

**1. Quiénes somos** (Página)

Objetivo: Asegurar la disponibilidad de los vehículos administrativos y ambulancias para la atención de emergencias, planificando y ejecutando sus planes de mantenimiento.

Funciones principales:

- Planificar el mantenimiento preventivo de ambulancias y vehículos.
- Gestionar el mantenimiento correctivo de las ambulancias.
- Coordinar la asignación de combustible a la flota.
- Coordinar mantenimiento y seguros de ambulancias, helicópteros y ambulancia marítima.
- Reportar diariamente el estado de la flota de ambulancias.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-12-07): Estado de la flota: 94 % de ambulancias disponibles

Descripción: Reporte semanal de disponibilidad de ambulancias (dato de ejemplo).

Texto: Esta semana la flota mantiene una disponibilidad del 94 %. Las unidades en taller regresarán al servicio antes del 15 de diciembre.

**3. Evento** (2026-12-16 07:00 a 15:00, Taller de flota): Revisión técnica de ambulancias antes de fin de año

Descripción: Inspección de frenos, llantas, luces y sirenas.

Texto: Cada base debe presentar sus ambulancias según el rol asignado.

**4. Documentos y formularios** (Página)

- **Bitácora diaria de vehículo**: Kilometraje, combustible y novedades.
- **Reporte de falla o accidente de ambulancia**: Formato de notificación.
- **Plan de mantenimiento preventivo de flota 2027**: Por unidad.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Conservación y Mantenimiento de Flota
- Extensión: 1306 (ejemplo)
- Correo: flota@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.

### Unidad de Gestión Documental

Descripción de la carpeta: Administración de archivos y documentos, y acceso a la información pública.

**1. Quiénes somos** (Página)

Objetivo: Coordinar y orientar técnicamente la administración de la documentación generada por las unidades, con base en la normativa vigente, garantizando la eficiencia en el acceso a la información pública.

Funciones principales:

- Dar seguimiento al Comité de Identificación y Clasificación Documental.
- Identificar, clasificar y ordenar los documentos de la Dirección.
- Definir lineamientos para conservar documentos físicos y digitales.
- Coordinar la valoración y disposición final de la documentación.

*Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026).*

**2. Anuncio** (Noticia, 2026-11-26): Transferencias documentales al archivo central

Descripción: Las unidades pueden programar sus transferencias de expedientes de 2024.

Texto: Gestión Documental recibirá las transferencias primarias según el calendario por unidad. Los expedientes deben ir foliados y con inventario.

**3. Evento** (2026-12-10 09:00 a 11:00, Sala de capacitación): Capacitación: organización de archivos de gestión

Descripción: Para enlaces documentales de cada unidad.

Texto: Se explicará cómo clasificar, foliar e inventariar los expedientes de cada unidad.

**4. Documentos y formularios** (Página)

- **Cuadro de clasificación documental**: Series documentales por unidad.
- **Formato de inventario de transferencia**: Para enviar expedientes.
- **Lineamientos de digitalización de documentos**: Calidad y nombres de archivo.

**5. Contacto** (Página)

- Jefatura: Jefe de la Unidad de Gestión Documental
- Extensión: 1307 (ejemplo)
- Correo: documental@sem132.demo (ejemplo)
- Ubicación: Oficinas centrales SEM 132 (ubicación de ejemplo)
- Horario: Lunes a viernes, 7:30 a.m. a 3:30 p.m.
