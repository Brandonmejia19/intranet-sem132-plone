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
