#!/usr/bin/env bash
# Instala el tema SEM132 Moderno en la instalación de Plone (~/plone por defecto).
# Uso:  bash instalar.sh            (o: PLONE_DIR=/otra/ruta bash instalar.sh)
set -euo pipefail

PLONE_DIR="${PLONE_DIR:-$HOME/plone}"
ORIGEN="$(cd "$(dirname "$0")" && pwd)"
DESTINO="$PLONE_DIR/src/sem132theme"
PIP="$PLONE_DIR/venv/bin/pip"
PY="$PLONE_DIR/venv/bin/python"

echo "== Plone en: $PLONE_DIR"
if [ ! -x "$PIP" ]; then
  echo "ERROR: no encuentro $PIP"
  echo "Indica la carpeta correcta así: PLONE_DIR=/ruta/a/plone bash instalar.sh"
  exit 1
fi

# 1. Copiar el paquete a ~/plone/src/sem132theme (si no estamos ya ahí)
mkdir -p "$PLONE_DIR/src"
if [ "$ORIGEN" != "$DESTINO" ]; then
  if [ -e "$DESTINO" ]; then
    RESPALDO="$DESTINO.respaldo-$(date +%Y%m%d-%H%M%S)"
    echo "== Ya existía $DESTINO; lo muevo a $RESPALDO"
    mv "$DESTINO" "$RESPALDO"
  fi
  cp -r "$ORIGEN" "$DESTINO"
  echo "== Copiado a $DESTINO"
fi

# 2. Instalar en modo editable (los cambios en los archivos se ven sin reinstalar)
echo "== Instalando el paquete en el entorno de Plone..."
if ! "$PIP" install --no-deps -e "$DESTINO"; then
  echo "== Reintentando sin aislamiento de compilación..."
  "$PIP" install --no-deps --no-build-isolation -e "$DESTINO"
fi

# 3. Comprobar que Plone lo va a cargar
"$PY" - <<'EOF'
from importlib.metadata import entry_points
import sem132theme, os
eps = [e for e in entry_points(group="z3c.autoinclude.plugin")
       if getattr(e, "dist", None) and e.dist.name == "sem132theme"]
carpeta = os.path.join(os.path.dirname(sem132theme.__file__), "theme")
print("== Paquete importado desde:", os.path.dirname(sem132theme.__file__))
print("== Carpeta del tema existe:", os.path.isdir(carpeta))
print("== Plone lo cargará automáticamente:", "sí" if eps else "NO (revisa setup.py)")
EOF

cat <<EOF

LISTO. Siguientes pasos:
  1. Detén Plone si está corriendo (Ctrl+C en su terminal).
  2. Arráncalo de nuevo:
       cd $PLONE_DIR && venv/bin/runwsgi -v instance/etc/zope.ini
  3. Abre  http://localhost:8080/Plone_prueba132/@@theming-controlpanel
     y pulsa "Activar" en "SEM132 Moderno".
  4. Para editar estilos abre en VS Code:
       $DESTINO/src/sem132theme/theme/css/sem132.css
EOF
