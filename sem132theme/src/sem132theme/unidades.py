# -*- coding: utf-8 -*-
"""Saber de qué unidad y gerencia es cada noticia o evento.

No hace falta llenar ningún campo: se mira la carpeta donde está el contenido.

    /Plone_prueba132 / <sección> / <unidad> / anuncio
                        |           |
                        |           +-- carpeta de la unidad  -> nombre de la unidad
                        +-- carpeta de la gerencia (Dirección, Gerencia Médica, ...)

La gerencia se reconoce por el TÍTULO de la carpeta de sección (no por su id,
porque los ids no coinciden con el nombre). La unidad se reconoce por palabras
clave en el título de su carpeta, para mostrar un nombre bonito y uno corto.

Para agregar una unidad o cambiar un nombre corto, edita las tablas de abajo.
Colores por gerencia: variables --sem-g-* en la sección 1 de sem132.css.
"""
import unicodedata
from datetime import datetime

import pytz
from plone import api

ZONA = pytz.timezone("America/El_Salvador")

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]

# (palabra en el título de la carpeta de sección, clave CSS, nombre)
# El orden importa: se usa la primera que coincida.
GERENCIAS = [
    ("gerencia medica", "medica", "Gerencia Médica"),
    ("gerencia administrativa", "admin", "Gerencia Administrativa"),
    ("direccion", "direccion", "Dirección"),
]
NOMBRE_GERENCIA = {clave: nombre for _, clave, nombre in GERENCIAS}

# (palabras que deben estar en el título de la carpeta, nombre completo, nombre corto)
UNIDADES = [
    (["proyectos", "cooperacion"], "Unidad de Proyectos y Cooperación", "Proyectos y Cooperación"),
    (["juridica"], "Unidad Jurídica", "Jurídica"),
    (["calidad"], "Unidad de Calidad", "Calidad"),
    (["cumplimiento"], "Unidad de Cumplimiento", "Cumplimiento"),
    (["planificacion"], "Unidad de Planificación y Sistema de Gestión", "Planificación"),
    (["auditoria"], "Unidad de Auditoría Interna", "Auditoría Interna"),
    (["gestion", "emergencias"], "Unidad de Gestión de Emergencias Médicas", "Gestión de Emergencias"),
    (["operativa"], "Unidad Operativa de Emergencias Médicas", "Operativa"),
    (["formacion"], "Unidad de Formación Continua", "Formación Continua"),
    (["sanitaria"], "Unidad de Gestión Sanitaria", "Gestión Sanitaria"),
    (["financiera"], "Unidad Financiera Institucional (UFI)", "UFI"),
    (["compras"], "Unidad de Compras Públicas", "Compras Públicas"),
    (["recursos", "humanos"], "Unidad de Recursos Humanos", "Recursos Humanos"),
    (["informatica"], "Unidad de Informática", "Informática"),
    (["infraestructura"], "Unidad de Infraestructura, Mantenimiento y Servicios Generales", "Infraestructura"),
    (["conservacion"], "Unidad de Conservación y Mantenimiento de Flota", "Flota"),
    (["documental"], "Unidad de Gestión Documental", "Gestión Documental"),
]


def normalizar(texto):
    """'UNIDAD  DE GESTIÓN' -> 'unidad de gestion' (sin tildes ni espacios dobles)."""
    texto = unicodedata.normalize("NFKD", texto or "")
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return " ".join(texto.lower().split())


def _nombre_unidad(titulo):
    t = normalizar(titulo)
    for claves, nombre, corto in UNIDADES:
        if all(c in t for c in claves):
            return nombre, corto
    # Unidad que no está en la tabla: se usa su título tal como está
    bonito = " ".join(titulo.split())
    if bonito.isupper():
        bonito = bonito.capitalize()
    corto = bonito
    for prefijo in ("Unidad de ", "Unidad "):
        if corto.lower().startswith(prefijo.lower()):
            corto = corto[len(prefijo):]
            break
    return bonito, corto[:1].upper() + corto[1:]


def _gerencia(titulo):
    t = normalizar(titulo)
    for palabra, clave, nombre in GERENCIAS:
        if palabra in t:
            return clave, nombre
    return "otra", " ".join(titulo.split()).capitalize()


class Clasificador(object):
    """Se crea una vez por página. Lee los títulos de las carpetas de primer y
    segundo nivel (aunque sean privadas: solo se usan sus títulos)."""

    def __init__(self):
        portal = api.portal.get()
        self.raiz = "/".join(portal.getPhysicalPath())
        self.portal_url = portal.absolute_url()
        catalogo = api.portal.get_tool("portal_catalog")
        self.carpetas = {}
        for b in catalogo.unrestrictedSearchResults(
                portal_type="Folder", path={"query": self.raiz, "depth": 2}):
            self.carpetas[b.getPath()] = b.Title or b.getId

    def info(self, ruta):
        """Ruta física de un contenido -> datos de su gerencia y unidad (o None)."""
        partes = ruta[len(self.raiz):].strip("/").split("/")
        if len(partes) < 2:
            return None  # está en la raíz del sitio
        seccion = self.raiz + "/" + partes[0]
        if seccion not in self.carpetas:
            return None
        clave, gerencia = _gerencia(self.carpetas[seccion])
        datos = {"gerencia_clave": clave, "gerencia": gerencia,
                 "unidad": gerencia, "corto": gerencia,
                 "unidad_url": self.portal_url + "/" + partes[0],
                 "gerencia_url": self.portal_url + "/" + partes[0]}
        unidad = seccion + "/" + partes[1]
        if len(partes) >= 3 and unidad in self.carpetas:
            datos["unidad"], datos["corto"] = _nombre_unidad(self.carpetas[unidad])
            datos["unidad_url"] = self.portal_url + "/" + partes[0] + "/" + partes[1]
            datos["unidad_ruta"] = unidad
        return datos

    def unidades(self):
        """Lista de gerencias con sus unidades, en el orden de las carpetas del sitio."""
        portal = api.portal.get()
        resultado = []
        for seccion in portal.objectValues():
            ruta = "/".join(seccion.getPhysicalPath())
            if ruta not in self.carpetas:
                continue
            clave, nombre = _gerencia(self.carpetas[ruta])
            hijos = []
            for hijo in seccion.objectValues():
                ruta_h = "/".join(hijo.getPhysicalPath())
                if ruta_h in self.carpetas:
                    completo, corto = _nombre_unidad(self.carpetas[ruta_h])
                    hijos.append({"nombre": completo, "corto": corto,
                                  "url": hijo.absolute_url(), "ruta": ruta_h})
            resultado.append({"clave": clave, "nombre": nombre,
                              "url": seccion.absolute_url(), "unidades": hijos})
        return resultado


# ----------------------------------------------------------------- fechas
def a_local(valor):
    """DateTime de Zope o datetime -> datetime en hora de El Salvador (o None)."""
    if not valor:
        return None
    if hasattr(valor, "asdatetime"):
        valor = valor.asdatetime()
    if not isinstance(valor, datetime) or valor.year < 1900:
        return None
    if valor.tzinfo is None:
        valor = ZONA.localize(valor)
    return valor.astimezone(ZONA)


def fecha_larga(d):
    return "%d de %s de %d" % (d.day, MESES[d.month - 1], d.year) if d else ""


def fecha_corta(d):
    return "%d %s." % (d.day, MESES[d.month - 1][:3]) if d else ""


def hora(d):
    if not d:
        return ""
    h = d.hour % 12 or 12
    return "%d:%02d %s" % (h, d.minute, "p.m." if d.hour >= 12 else "a.m.")
