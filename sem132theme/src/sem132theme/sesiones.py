# -*- coding: utf-8 -*-
"""Sesiones activas y últimas sesiones de la intranet.

- Cada inicio y cierre de sesión se guarda en el sitio (últimos 300 registros),
  con usuario, fecha, hora e IP.
- La actividad reciente de cada usuario se lleva en memoria: si alguien hizo
  algo en los últimos MINUTOS_ACTIVA minutos, cuenta como sesión activa.
  Esta lista se vacía al reiniciar Plone (el historial no).
- La página @@sesiones (solo administradores) muestra las tres tablas.

Se registra en configure.zcml. Plantilla: sesiones.pt.
"""
from datetime import datetime, timedelta
from threading import Lock

import pytz
from AccessControl import getSecurityManager
from persistent.list import PersistentList
from plone import api
from Products.Five.browser import BrowserView
from zope.annotation.interfaces import IAnnotations
from zope.globalrequest import getRequest

ZONA = pytz.timezone("America/El_Salvador")
MINUTOS_ACTIVA = 15          # actividad en los últimos N minutos = sesión activa
MAX_REGISTROS = 300          # cuántos inicios/cierres de sesión se guardan
CLAVE = "sem132theme.sesiones"

_ACTIVIDAD = {}              # userid -> {"ultima": datetime, "ip": str, "pagina": str}
_CANDADO = Lock()


def _ahora():
    return datetime.now(ZONA)


def _ip(request):
    if request is None:
        return ""
    reenviada = request.get("HTTP_X_FORWARDED_FOR", "")
    return (reenviada.split(",")[0].strip() if reenviada else request.get("REMOTE_ADDR", "")) or ""


def _registro():
    """Lista persistente guardada en el sitio, creada la primera vez."""
    sitio = api.portal.get()
    anotaciones = IAnnotations(sitio)
    if CLAVE not in anotaciones:
        anotaciones[CLAVE] = PersistentList()
    return anotaciones[CLAVE]


def _userid(evento):
    usuario = getattr(evento, "object", None) or getattr(evento, "principal", None)
    if usuario is None:
        return None
    return usuario.getId() if hasattr(usuario, "getId") else str(usuario)


_EXTENSIONES = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico", ".css", ".js",
                ".map", ".woff", ".woff2", ".ttf", ".json")
_MARCAS = ("++resource++", "++plone++", "++theme++", "++webresource++", "@@site-logo",
           "@@images", "/@@search", "@@ajax-search", "@@qsOptions", "@@getVocabulary")


def _es_recurso(ruta):
    """True para imágenes, CSS, JS y llamadas internas: no cuentan como página visitada."""
    minuscula = ruta.lower()
    return minuscula.endswith(_EXTENSIONES) or any(m in ruta for m in _MARCAS)


# --------------------------------------------------------------- suscriptores

def al_iniciar_sesion(evento):
    userid = _userid(evento)
    if not userid:
        return
    request = getRequest()
    ahora = _ahora()
    try:
        registro = _registro()
        registro.append({"usuario": userid, "inicio": ahora, "fin": None, "ip": _ip(request)})
        if len(registro) > MAX_REGISTROS:
            del registro[: len(registro) - MAX_REGISTROS]
    except Exception:  # nunca impedir que alguien inicie sesión
        pass
    with _CANDADO:
        _ACTIVIDAD[userid] = {"ultima": ahora, "ip": _ip(request), "pagina": ""}


def al_cerrar_sesion(evento):
    userid = _userid(evento)
    if not userid:
        return
    with _CANDADO:
        _ACTIVIDAD.pop(userid, None)
    try:
        registro = _registro()
        for i in range(len(registro) - 1, -1, -1):
            dato = registro[i]
            if dato["usuario"] == userid and dato["fin"] is None:
                registro[i] = dict(dato, fin=_ahora())   # reemplazar para que se guarde
                break
    except Exception:
        pass


def al_visitar(evento):
    """Después de cada página: anota la actividad del usuario con sesión."""
    usuario = getSecurityManager().getUser()
    if usuario is None or usuario.getUserName() == "Anonymous User":
        return
    request = evento.request
    ruta = request.get("PATH_INFO", "") or ""
    if _es_recurso(ruta):
        return
    with _CANDADO:
        _ACTIVIDAD[usuario.getId()] = {
            "ultima": _ahora(), "ip": _ip(request), "pagina": ruta,
        }


# --------------------------------------------------------------------- vista

def _fecha(valor):
    """DateTime de Zope o datetime -> datetime con zona de El Salvador (o None)."""
    if not valor:
        return None
    if hasattr(valor, "asdatetime"):           # DateTime de Zope
        valor = valor.asdatetime()
    if valor.tzinfo is None:
        valor = pytz.utc.localize(valor)
    if valor.year <= 2000:                     # Plone usa 2000-01-01 como "nunca"
        return None
    return valor.astimezone(ZONA)


def _texto_fecha(valor):
    valor = _fecha(valor)
    return valor.strftime("%d/%m/%Y %H:%M") if valor else ""


def _hace(valor, ahora):
    segundos = int((ahora - valor).total_seconds())
    if segundos < 60:
        return "hace menos de un minuto"
    minutos = segundos // 60
    return "hace %d min" % minutos if minutos < 60 else "hace %d h %d min" % (minutos // 60, minutos % 60)


class SesionesView(BrowserView):

    minutos_activa = MINUTOS_ACTIVA

    def _nombre(self, userid):
        miembro = api.user.get(userid=userid)
        if miembro is None:
            return userid
        return miembro.getProperty("fullname") or userid

    def activas(self):
        ahora = _ahora()
        limite = ahora - timedelta(minutes=MINUTOS_ACTIVA)
        with _CANDADO:
            copia = dict(_ACTIVIDAD)
        filas = []
        for userid, dato in copia.items():
            if dato["ultima"] < limite:
                continue
            filas.append({
                "usuario": userid, "nombre": self._nombre(userid), "ip": dato["ip"],
                "ultima": dato["ultima"].strftime("%H:%M:%S"), "hace": _hace(dato["ultima"], ahora),
                "pagina": dato["pagina"], "orden": dato["ultima"],
            })
        return sorted(filas, key=lambda f: f["orden"], reverse=True)

    def ultimas(self, cantidad=50):
        try:
            registro = list(_registro())
        except Exception:
            registro = []
        activos = {f["usuario"] for f in self.activas()}
        ya_marcado = set()          # solo el ingreso más reciente de un usuario activo es "activa"
        filas = []
        for dato in reversed(registro[-cantidad:]):
            if dato["fin"]:
                minutos = int((dato["fin"] - dato["inicio"]).total_seconds() // 60)
                duracion = "%d min" % minutos if minutos < 60 else "%d h %d min" % (minutos // 60, minutos % 60)
                estado = "cerrada"
            elif dato["usuario"] in activos and dato["usuario"] not in ya_marcado:
                duracion, estado = "", "activa"
            else:
                # cerró el navegador sin "Salir" o la sesión expiró
                duracion, estado = "", "sin cierre"
            ya_marcado.add(dato["usuario"])
            filas.append({
                "usuario": dato["usuario"], "nombre": self._nombre(dato["usuario"]),
                "inicio": _texto_fecha(dato["inicio"]), "fin": _texto_fecha(dato["fin"]) or "—",
                "duracion": duracion, "estado": estado, "ip": dato["ip"],
            })
        return filas

    def por_usuario(self):
        """Último ingreso de cada usuario según Plone (incluye ingresos anteriores
        a instalar esta página)."""
        # inicio más reciente según nuestro registro (Plone no siempre actualiza login_time)
        try:
            registro = list(_registro())
        except Exception:
            registro = []
        propio = {}
        for dato in registro:
            propio[dato["usuario"]] = dato["inicio"]
        filas = []
        for miembro in api.user.get_users():
            ultimo = _fecha(miembro.getProperty("login_time", None))
            nuestro = _fecha(propio.get(miembro.getId()))
            if nuestro and (ultimo is None or nuestro > ultimo):
                ultimo = nuestro
            anterior = _fecha(miembro.getProperty("last_login_time", None))
            filas.append({
                "usuario": miembro.getId(), "nombre": miembro.getProperty("fullname") or miembro.getId(),
                "ultimo": ultimo.strftime("%d/%m/%Y %H:%M") if ultimo else "Nunca",
                "anterior": anterior.strftime("%d/%m/%Y %H:%M") if anterior else "—",
                "orden": ultimo,
            })
        con_fecha = sorted([f for f in filas if f["orden"]], key=lambda f: f["orden"], reverse=True)
        return con_fecha + [f for f in filas if not f["orden"]]
