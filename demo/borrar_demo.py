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
