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
