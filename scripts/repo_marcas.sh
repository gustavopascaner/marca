#!/bin/bash
# Sincroniza ~/.config/motion/brands con el repo privado marcas-clientes.
#   repo_marcas.sh bajar              → trae lo último del repo
#   repo_marcas.sh subir <slug> [msg] → sube solo la carpeta de esa marca
# Solo viaja la definición de la marca (brand.json, IDENTIDAD.md, logo, fuentes).
# La web, el PDF, los videos y los guiones quedan en <slug>_MARCA/ y no se suben.
set -u
DIR="$HOME/.config/motion/brands"
REPO="https://github.com/gustavopascaner/marcas-clientes.git"

if [ ! -d "$DIR/.git" ]; then
  if [ -d "$DIR" ] && [ -n "$(ls -A "$DIR" 2>/dev/null)" ]; then
    echo "⚠️  $DIR existe pero no está conectada al repo. Moverla y clonar:"
    echo "   mv \"$DIR\" \"$DIR.local\" && git clone $REPO \"$DIR\""
    exit 2
  fi
  mkdir -p "$(dirname "$DIR")" && git clone -q "$REPO" "$DIR" || { echo "⚠️  No pude clonar $REPO (¿acceso a GitHub?)"; exit 2; }
  echo "✓ repo clonado en $DIR"
fi
cd "$DIR" || exit 2

bajar() {
  if ! git pull -q --rebase --autostash 2>/tmp/repo_marcas.err; then
    git rebase --abort 2>/dev/null
    echo "⚠️  No pude traer lo último (conflicto o sin conexión):"; cat /tmp/repo_marcas.err
    return 1
  fi
  echo "✓ marcas al día ($(git log -1 --format='%h %an: %s'))"
}

case "${1:-}" in
  bajar) bajar ;;
  subir)
    slug="${2:?falta el slug}"; msg="${3:-marca: $slug}"
    [ -d "$slug" ] || { echo "⚠️  No existe la marca $slug"; exit 2; }
    git add -A -- "$slug"
    if git diff --cached --quiet; then echo "✓ $slug sin cambios para subir"; exit 0; fi
    git commit -q -m "$msg" -- "$slug" || exit 1
    bajar || { echo "⚠️  El cambio de $slug quedó guardado local pero sin subir. Ver el conflicto antes de seguir."; exit 1; }
    git push -q 2>/tmp/repo_marcas.err || { echo "⚠️  No pude subir:"; cat /tmp/repo_marcas.err; exit 1; }
    echo "✓ $slug subida a marcas-clientes ($(git log -1 --format=%h))" ;;
  *) echo "uso: repo_marcas.sh bajar | subir <slug> [mensaje]"; exit 2 ;;
esac
