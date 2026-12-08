#!/bin/sh
# Render the Mermaid diagrams written inline in the chapters.
#
# Every block
#     \begin{mermaid}[includegraphics options]{name}
#     ...mermaid source...
#     \end{mermaid}
# in latex/editaveis/*.tex is extracted to figuras/mermaid/<name>.mmd and rendered to
# figuras/mermaid/<name>.pdf (common indentation removed); the Makefile converts the PDF to EPS for the latex/dvips chain.
# Only diagrams whose source changed are re-rendered. Run by the `mermaid` service of
# docker-compose.yml, before the `latex` service.
set -eu
SRC=${SRC:-/data/editaveis}
OUT=${OUT:-/data/figuras/mermaid}
CONFIG=${CONFIG:-/mermaid/config.json}
mkdir -p "$OUT"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

for tex in "$SRC"/*.tex; do
  awk -v out="$TMP" -v src="$(basename "$tex")" '
    !inside && /^[ \t]*\\begin[{]mermaid[}]/ {
      if (!match($0, /[{][A-Za-z0-9_-]+[}][ \t]*$/)) { print src ":" NR ": mermaid block without a {name}" > "/dev/stderr"; exit 1 }
      name = substr($0, RSTART + 1, RLENGTH - 1); sub(/[}][ \t]*$/, "", name)
      file = out "/" name ".mmd"
      if (name in seen) { print src ":" NR ": duplicate mermaid name " name > "/dev/stderr"; exit 1 }
      seen[name] = 1; n = 0; inside = 1; next
    }
    inside && /^[ \t]*\\end[{]mermaid[}]/ {
      # remove the indentation common to all non-blank lines (keeps YAML frontmatter nesting)
      min = -1
      for (i = 1; i <= n; i++) if (line[i] ~ /[^ \t]/) { match(line[i], /^[ \t]*/); if (min < 0 || RLENGTH < min) min = RLENGTH }
      for (i = 1; i <= n; i++) print substr(line[i], min + 1) > file
      close(file); inside = 0; next
    }
    inside { line[++n] = $0 }
  ' "$tex"
done

count=0
for mmd in "$TMP"/*.mmd; do
  [ -e "$mmd" ] || break
  name=$(basename "$mmd" .mmd)
  count=$((count + 1))
  if [ -f "$OUT/$name.pdf" ] && cmp -s "$mmd" "$OUT/$name.mmd"; then
    echo "unchanged  $name"; continue
  fi
  echo "rendering  $name"
  mmdc -p /puppeteer-config.json -c "$CONFIG" -b white -i "$mmd" -o "$OUT/$name.pdf" -q
  cp "$mmd" "$OUT/$name.mmd"
  rm -f "$OUT/$name.eps"
done

# Drop the outputs of diagrams that no longer exist in the chapters.
for old in "$OUT"/*.mmd; do
  [ -e "$old" ] || break
  name=$(basename "$old" .mmd)
  if [ ! -e "$TMP/$name.mmd" ]; then echo "removing   $name"; rm -f "$OUT/$name".*; fi
done
echo "$count mermaid diagram(s)"
