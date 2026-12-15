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
