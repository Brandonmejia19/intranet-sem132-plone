"""Paquete del tema SEM132 Moderno para Plone 6 (Classic UI).

Se instala en modo editable (pip install -e), así que cualquier cambio
que hagas en src/sem132theme/theme/ se ve en Plone sin reinstalar.
"""
from setuptools import find_packages, setup

setup(
    name="sem132theme",
    version="1.0.0",
    description="Tema moderno para Plone 6 basado en Barceloneta",
    packages=find_packages("src"),
    package_dir={"": "src"},
    include_package_data=True,
    package_data={"sem132theme": ["*.zcml", "*.pt", "theme/*", "theme/css/*", "theme/img/*"]},
    zip_safe=False,
    python_requires=">=3.10",
    # Este punto de entrada hace que Plone cargue configure.zcml
    # automáticamente al arrancar (plone.autoinclude).
    entry_points={
        "z3c.autoinclude.plugin": ["target = plone"],
    },
)
