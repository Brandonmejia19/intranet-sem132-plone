# -*- coding: utf-8 -*-
"""Activa la portada nueva (@@inicio-sem) y deja las vistas nuevas en el menú Mostrar.

- Plone Site: agrega "inicio-sem" a sus vistas y la pone como vista del inicio.
- Carpetas: agrega "unidad" (Página de unidad) junto al carrusel. No cambia la
  vista de ninguna carpeta.

Uso, con Plone DETENIDO y después de respaldar Data.fs:
    cd ~/plone && venv/bin/zconsole run instance/etc/zope.conf ~/intranet-sem132-plone/herramientas/activar_inicio.py

Para volver a la portada anterior: Inicio > Mostrar > Vista de documento
(o cambiar VISTA_INICIO por "document_view" y ejecutar de nuevo).
"""
import transaction
from AccessControl.SecurityManagement import newSecurityManager
from AccessControl.SpecialUsers import system
from plone import api
from Testing.makerequest import makerequest
from zope.component.hooks import setSite

SITIO = "Plone_prueba132"
VISTA_INICIO = "inicio-sem"

app = makerequest(app)  # noqa: F821
newSecurityManager(None, system)
sitio = app[SITIO]
setSite(sitio)
tipos = api.portal.get_tool("portal_types")

for tipo, vista in ((sitio.portal_type, "inicio-sem"), ("Folder", "unidad")):
    fti = tipos[tipo]
    if vista not in fti.view_methods:
        fti.view_methods = tuple(fti.view_methods) + (vista,)
        print("Vista '%s' agregada al menú Mostrar de '%s'." % (vista, tipo))

print("Vista del inicio: %s -> %s" % (sitio.getLayout(), VISTA_INICIO))
sitio.setLayout(VISTA_INICIO)
transaction.commit()
print("INICIO_OK")
