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
