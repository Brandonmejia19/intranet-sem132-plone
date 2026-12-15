# -*- coding: utf-8 -*-
"""Vistas nuevas de la intranet (registradas en configure.zcml):

  @@inicio-sem   portada del sitio: accesos, avisos, noticias con su unidad,
                 calendario del mes y lista de unidades        -> inicio.pt
  @@calendario   calendario de eventos por mes o en lista     -> calendario.pt
  @@noticias     todas las noticias, filtrables por gerencia y unidad -> noticias.pt
  unidad         vista para la carpeta de una unidad (menú Mostrar)    -> unidad.pt

La unidad/gerencia de cada elemento la calcula unidades.py.
Estilos: sección 18 de theme/css/sem132.css.
"""
import calendar
import json
from datetime import date, datetime, timedelta

from DateTime import DateTime
from plone import api
from Products.Five.browser import BrowserView

from .unidades import (DIAS, MESES, NOMBRE_GERENCIA, ZONA, Clasificador,
                       a_local, fecha_corta, fecha_larga, hora)

# Accesos rápidos de la portada: (título, descripción, ruta dentro del sitio, icono)
# Si la ruta no existe o el usuario no puede verla, el acceso no se muestra.
ACCESOS = [
    ("Normativa y MOF", "Manuales y acuerdos vigentes", "emergencias/institucional", "libro"),
    ("Noticias", "De todas las unidades", "@@noticias", "megafono"),
    ("Calendario", "Eventos y capacitaciones", "@@calendario", "calendario"),
    ("Soporte informático", "Reportar un problema",
     "unidad-de-calidad/unidad-de-informatica/contacto", "soporte"),
]

_SVG = ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>')
ICONOS = {
    "libro": _SVG % '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M8 7h7"/>',
    "megafono": _SVG % '<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1z"/><path d="M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12"/>',
    "calendario": _SVG % '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
    "soporte": _SVG % '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17h.01"/>',
}

FILTROS = [("", "Todas")] + [(k, NOMBRE_GERENCIA[k]) for k in ("direccion", "medica", "admin")]


def _recortar(texto, largo=160):
    texto = texto or ""
    if len(texto) > largo:
        texto = texto[:largo - 3].rsplit(" ", 1)[0] + "…"
    return texto


def _hoy():
    return datetime.now(ZONA).date()


def _dt(d, fin=False):
    """date -> DateTime al inicio (o final) de ese día en El Salvador, para el catálogo."""
    t = datetime(d.year, d.month, d.day, 23, 59, 59) if fin else datetime(d.year, d.month, d.day)
    return DateTime(ZONA.localize(t))


class _Base(BrowserView):
    """Funciones comunes: clasificador de unidades, noticias y eventos."""

    ocultar_columnas = False

    def __call__(self):
        if self.ocultar_columnas:
            # Sin portlets a los lados: la vista ya trae noticias y eventos
            self.request.set("disable_plone.leftcolumn", 1)
            self.request.set("disable_plone.rightcolumn", 1)
        return self.index()

    @property
    def clasificador(self):
        if not hasattr(self, "_clasificador"):
            self._clasificador = Clasificador()
        return self._clasificador

    @property
    def portal_url(self):
        return api.portal.get().absolute_url()

    def _vacio(self):
        return {"gerencia_clave": "otra", "gerencia": "", "unidad": "", "corto": "",
                "unidad_url": "", "gerencia_url": ""}

    def noticia(self, b):
        info = self.clasificador.info(b.getPath()) or self._vacio()
        fecha = a_local(b.effective) or a_local(b.created)
        return dict(info, url=b.getURL(), titulo=b.Title,
                    descripcion=_recortar(b.Description),
                    fecha_larga=fecha_larga(fecha), fecha_corta=fecha_corta(fecha))

    def buscar_noticias(self, ruta=None, limite=None):
        consulta = dict(portal_type="News Item", sort_on="effective", sort_order="reverse")
        if ruta:
            consulta["path"] = ruta
        if limite:
            consulta["sort_limit"] = limite
        brains = api.content.find(**consulta)
        return [self.noticia(b) for b in (brains[:limite] if limite else brains)]

    def evento(self, b, hoy=None):
        info = self.clasificador.info(b.getPath()) or self._vacio()
        ini, fin = a_local(b.start), a_local(b.end)
        fin = fin or ini
        hoy = hoy or _hoy()
        return dict(info, url=b.getURL(), titulo=b.Title, lugar=b.location or "",
                    inicio=ini, fin=fin,
                    dia=ini.day, mes=MESES[ini.month - 1][:3],
                    horario="%s – %s" % (hora(ini), hora(fin)) if fin != ini else hora(ini),
                    es_hoy=ini.date() <= hoy <= fin.date())

    def buscar_eventos(self, desde, hasta, ruta=None):
        """Eventos que tocan el rango de fechas [desde, hasta] (objetos date)."""
        consulta = dict(portal_type="Event", sort_on="start",
                        start={"query": _dt(hasta, fin=True), "range": "max"},
                        end={"query": _dt(desde), "range": "min"})
        if ruta:
            consulta["path"] = ruta
        hoy = _hoy()
        return [self.evento(b, hoy) for b in api.content.find(**consulta)]

    def filtros(self, actual, url_base):
        """Botones Todas / Dirección / G. Médica / G. Administrativa."""
        return [{"clave": k or "todas", "nombre": n, "activo": k == actual,
                 "url": url_base + ("?g=" + k if k else "")}
                for k, n in FILTROS]


# ======================================================================= INICIO
class InicioView(_Base):
    ocultar_columnas = True

    def accesos(self):
        portal = api.portal.get()
        resultado = []
        for titulo, desc, ruta, icono in ACCESOS:
            if not ruta.startswith("@@"):
                try:
                    obj = portal.restrictedTraverse(ruta)
                except Exception:
                    continue  # no existe o el usuario no tiene permiso
                url = obj.absolute_url()
            else:
                url = portal.absolute_url() + "/" + ruta
            resultado.append({"titulo": titulo, "descripcion": desc, "url": url,
                              "icono": ICONOS[icono]})
        return resultado

    def texto(self):
        texto = getattr(self.context, "text", None)
        salida = texto.output if texto is not None else ""
        return salida if salida and salida.strip() not in ("", "<p></p>") else ""

    def noticias(self):
        # Se traen 18 y el filtro por gerencia (en el navegador) muestra hasta 6
        return self.buscar_noticias(limite=18)

    def hoy_texto(self):
        h = _hoy()
        return "%s %d de %s" % (DIAS[h.weekday()], h.day, MESES[h.month - 1])

    def _eventos_rango(self):
        if not hasattr(self, "_eventos"):
            h = _hoy()
            desde = (h.replace(day=1) - timedelta(days=45)).replace(day=1)
            self._eventos = self.buscar_eventos(desde, h + timedelta(days=150))
        return self._eventos

    def eventos_hoy(self):
        return len([e for e in self._eventos_rango() if e["es_hoy"]])

    def proximos(self):
        ahora = datetime.now(ZONA)
        return [e for e in self._eventos_rango() if e["fin"] >= ahora][:5]

    def datos_calendario(self):
        """JSON para el mini calendario (lo dibuja el JavaScript de inicio.pt)."""
        eventos = []
        for e in self._eventos_rango():
            eventos.append({
                "t": e["titulo"], "url": e["url"], "lugar": e["lugar"],
                "ini": e["inicio"].strftime("%Y-%m-%d"), "fin": e["fin"].strftime("%Y-%m-%d"),
                "dia": e["dia"], "mes": e["mes"], "horario": e["horario"],
                "g": e["gerencia_clave"], "corto": e["corto"], "unidad": e["unidad"],
            })
        return json.dumps({"hoy": _hoy().isoformat(), "eventos": eventos})

    def unidades(self):
        return self.clasificador.unidades()


# ======================================================================= CALENDARIO
class CalendarioView(_Base):
    ocultar_columnas = True

    def update(self):
        if hasattr(self, "_mes"):
            return
        hoy = _hoy()
        try:
            a, m = [int(x) for x in self.request.get("mes", "").split("-")]
            self._mes = date(a, m, 1)
        except (ValueError, TypeError):
            self._mes = hoy.replace(day=1)
        g = self.request.get("g", "")
        self.gerencia = g if g in NOMBRE_GERENCIA else ""
        self.modo = "lista" if self.request.get("modo") == "lista" else "mes"
        ultimo = calendar.monthrange(self._mes.year, self._mes.month)[1]
        self.primer_dia = self._mes - timedelta(days=self._mes.weekday())  # lunes
        fin_mes = self._mes.replace(day=ultimo)
        self.ultimo_dia = fin_mes + timedelta(days=6 - fin_mes.weekday())  # domingo
        eventos = self.buscar_eventos(self.primer_dia, self.ultimo_dia)
        self.eventos = [e for e in eventos
                        if not self.gerencia or e["gerencia_clave"] == self.gerencia]

    def _url(self, mes=None, g=None, modo=None):
        mes = mes or self._mes
        g = self.gerencia if g is None else g
        modo = modo or self.modo
        url = "%s/@@calendario?mes=%d-%02d" % (self.portal_url, mes.year, mes.month)
        if g:
            url += "&g=" + g
        if modo == "lista":
            url += "&modo=lista"
        return url

    def titulo_mes(self):
        self.update()
        return "%s %d" % (MESES[self._mes.month - 1].capitalize(), self._mes.year)

    def navegacion(self):
        self.update()
        anterior = (self._mes - timedelta(days=1)).replace(day=1)
        siguiente = (self._mes + timedelta(days=32)).replace(day=1)
        return {"anterior": self._url(anterior), "siguiente": self._url(siguiente),
                "hoy": self._url(_hoy().replace(day=1)),
                "mes": self._url(modo="mes"), "lista": self._url(modo="lista")}

    def filtros_cal(self):
        self.update()
        return [{"clave": k or "todas", "nombre": n, "activo": k == self.gerencia,
                 "url": self._url(g=k)} for k, n in FILTROS]

    def nombres_dias(self):
        return [d.capitalize() for d in DIAS]

    def semanas(self):
        self.update()
        hoy = _hoy()
        semanas, dia = [], self.primer_dia
        while dia <= self.ultimo_dia:
            semana = []
            for _ in range(7):
                semana.append({
                    "num": dia.day,
                    "clases": " ".join(c for c in [
                        "sem-cal__celda",
                        "sem-cal__celda--fuera" if dia.month != self._mes.month else "",
                        "sem-cal__celda--hoy" if dia == hoy else "",
                        "sem-cal__celda--finde" if dia.weekday() > 4 else ""] if c),
                    "eventos": [dict(e, continua=e["inicio"].date() != dia)
                                for e in self.eventos
                                if e["inicio"].date() <= dia <= e["fin"].date()],
                })
                dia += timedelta(days=1)
            semanas.append(semana)
        return semanas

    def lista(self):
        self.update()
        grupos = {}
        for e in self.eventos:
            d = e["inicio"].date()
            if d.month != self._mes.month:
                continue
            grupos.setdefault(d, []).append(e)
        hoy = _hoy()
        return [{"dia": "%s %d" % (DIAS[d.weekday()], d.day), "mes": MESES[d.month - 1],
                 "es_hoy": d == hoy, "eventos": grupos[d]} for d in sorted(grupos)]


# ======================================================================= NOTICIAS
class NoticiasView(_Base):
    ocultar_columnas = True
    LIMITE = 90

    def update(self):
        if hasattr(self, "gerencia"):
            return
        g = self.request.get("g", "")
        self.gerencia = g if g in NOMBRE_GERENCIA else ""
        self.unidad = self.request.get("unidad", "")
        rutas = {u["ruta"] for s in self.clasificador.unidades() for u in s["unidades"]}
        if self.unidad not in rutas:
            self.unidad = ""

    def filtros_not(self):
        self.update()
        return self.filtros(self.gerencia, self.portal_url + "/@@noticias")

    def opciones_unidad(self):
        self.update()
        grupos = []
        for s in self.clasificador.unidades():
            if self.gerencia and s["clave"] != self.gerencia:
                continue
            grupos.append({"nombre": s["nombre"], "unidades": [
                dict(u, elegida=u["ruta"] == self.unidad) for u in s["unidades"]]})
        return grupos

    def noticias(self):
        self.update()
        lista = self.buscar_noticias(ruta=self.unidad or None)
        if self.gerencia:
            lista = [n for n in lista if n["gerencia_clave"] == self.gerencia]
        return lista[:self.LIMITE]


# ======================================================================= UNIDAD
class UnidadView(_Base):
    """Vista para la carpeta de una unidad: sus noticias, eventos, páginas y contacto."""
    ocultar_columnas = True  # los portlets repetirían noticias y eventos de todo el sitio

    def info(self):
        ruta = "/".join(self.context.getPhysicalPath())
        return self.clasificador.info(ruta + "/x") or self._vacio()

    def _ruta(self):
        return "/".join(self.context.getPhysicalPath())

    def noticias(self):
        return self.buscar_noticias(ruta=self._ruta(), limite=5)

    def eventos(self):
        hoy = _hoy()
        return self.buscar_eventos(hoy, hoy + timedelta(days=365), ruta=self._ruta())[:5]

    def contacto(self):
        doc = self.context.get("contacto") if hasattr(self.context, "get") else None
        texto = getattr(doc, "text", None)
        return texto.output if texto is not None else ""

    def paginas(self):
        """Lo demás que hay en la carpeta (páginas, archivos, enlaces, subcarpetas)."""
        brains = api.content.find(context=self.context, depth=1,
                                  sort_on="getObjPositionInParent")
        return [{"url": b.getURL(), "titulo": b.Title, "descripcion": b.Description or ""}
                for b in brains
                if b.portal_type not in ("News Item", "Event") and b.getId != "contacto"]

    def todas_url(self):
        return "%s/@@noticias?unidad=%s" % (self.portal_url, self._ruta())
