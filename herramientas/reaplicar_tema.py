# -*- coding: utf-8 -*-
"""Vuelve a aplicar el tema sem132 para que Plone relea manifest.cfg
(reglas de Diazo de Barceloneta). Uso, con Plone DETENIDO:
    cd ~/plone && venv/bin/zconsole run instance/etc/zope.conf reaplicar_tema.py
"""
import transaction
from AccessControl.SecurityManagement import newSecurityManager
from AccessControl.SpecialUsers import system
from plone.app.theming.utils import applyTheme, getTheme
from plone.registry.interfaces import IRegistry
from plone.app.theming.interfaces import IThemeSettings
from Testing.makerequest import makerequest
from zope.component import getUtility
from zope.component.hooks import setSite

app = makerequest(app)  # noqa: F821
newSecurityManager(None, system)
sitio = app["Plone_prueba132"]
setSite(sitio)
ajustes = getUtility(IRegistry).forInterface(IThemeSettings, False)
print("Antes:   rules=%r  prefix=%r  enabled=%r" % (ajustes.rules, ajustes.absolutePrefix, ajustes.enabled))
applyTheme(getTheme("sem132"))
ajustes.enabled = True
transaction.commit()
print("Despues: rules=%r  prefix=%r  enabled=%r" % (ajustes.rules, ajustes.absolutePrefix, ajustes.enabled))
print("TEMA_OK")
