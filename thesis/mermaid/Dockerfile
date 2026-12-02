# Renders the Mermaid diagrams written inline in the chapters (see render.sh).
FROM minlag/mermaid-cli:12.0.0

# Latin Modern, the thesis typeface, so diagram labels match the body text.
USER root
RUN apk add --no-cache texmf-dist-fontsrecommended fontconfig \
 && mkdir -p /usr/share/fonts/lm \
 && cp /usr/share/texmf-dist/fonts/opentype/public/lm/*.otf /usr/share/fonts/lm/ \
 && fc-cache -f
USER mermaidcli

COPY render.sh config.json /mermaid/
ENTRYPOINT ["sh", "/mermaid/render.sh"]
