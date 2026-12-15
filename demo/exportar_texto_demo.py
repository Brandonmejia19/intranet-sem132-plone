# -*- coding: utf-8 -*-
"""Genera texto_demo.md con todo el contenido de demostración, por si se quiere
cargar a mano en Plone o copiar a un documento. No necesita Plone.

Uso:
    cd ~/plone/demo && python3 exportar_texto_demo.py
"""
from contenido_demo import HORARIO, SECCIONES, UBICACION, UNIDADES


def unidad_md(d):
    nota = ("Fuente: Manual de organización y funciones de la DSEM, Acuerdo n.º 35 (2026)."
            if d["fuente"] == "manual" else "Texto de ejemplo: el manual no detalla esta unidad.")
    a, e = d["anuncio"], d["evento"]
    lineas = [
        "### %s" % d["nombre"],
        "",
        "Descripción de la carpeta: %s" % d["descripcion"],
        "",
        "**1. Quiénes somos** (Página)",
        "",
        "Objetivo: %s" % d["objetivo"],
        "",
        "Funciones principales:",
        "",
    ]
    lineas += ["- %s" % f for f in d["funciones"]]
    lineas += [
        "",
        "_%s_" % nota,
        "",
        "**2. Anuncio** (Noticia, %s): %s" % (a["fecha"], a["titulo"]),
        "",
        "Descripción: %s" % a["descripcion"],
        "",
        "Texto: %s" % a["texto"],
        "",
        "**3. Evento** (%s a %s, %s): %s" % (e["inicio"], e["fin"][-5:], e["lugar"], e["titulo"]),
        "",
        "Descripción: %s" % e["descripcion"],
        "",
        "Texto: %s" % e["texto"],
        "",
        "**4. Documentos y formularios** (Página)",
        "",
    ]
    lineas += ["- **%s**: %s" % (n, t) for n, t in d["documentos"]]
    lineas += [
        "",
        "**5. Contacto** (Página)",
        "",
        "- Jefatura: Jefe de la %s" % d["nombre"],
        "- Extensión: %s (ejemplo)" % d["extension"],
        "- Correo: %s (ejemplo)" % d["correo"],
        "- Ubicación: %s" % UBICACION,
        "- Horario: %s" % HORARIO,
        "",
    ]
    return "\n".join(lineas)


def generar(seccion=None):
    partes = []
    for clave, titulo in SECCIONES.items():
        if seccion and clave != seccion:
            continue
        partes.append("## %s\n" % titulo)
        partes += [unidad_md(d) for d in UNIDADES if d["seccion"] == clave]
    return "\n".join(partes)


if __name__ == "__main__":
    with open("texto_demo.md", "w", encoding="utf-8") as f:
        f.write("# Contenido de demostración por unidad\n\n" + generar())
    print("Generado texto_demo.md")
