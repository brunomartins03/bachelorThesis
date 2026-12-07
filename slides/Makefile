SLIDES_DIR := .
DOC        ?= main
OUTPUT     := $(SLIDES_DIR)/$(DOC).pdf
COMPOSE    := docker compose

THESIS     := ../thesis/latex
TABLES     := results_tables/poc results_tables/e1_published results_tables/e1_strata \
              results_tables/e2_tasks results_tables/e3_stagea mapping_tables/studies_overview

.PHONY: all build image clean distclean pull open assets

all: build

# Refresh the assets copied or rendered from the thesis (the Docker build mounts only this
# folder): mapping charts at slide size, the generated result tables, and the SMR studies list.
assets:
	cd ../codes/mapping_analysis && uv run python ../../slides/scripts/render_mapping_figures.py ../../slides/figures
	for t in $(TABLES); do cp $(THESIS)/editaveis/$$t.tex tables/; done
	python3 scripts/compact_studies.py

image:
	$(COMPOSE) build

build: image
	DOC=$(DOC) $(COMPOSE) run --rm latex

clean:
	@echo "Removing auxiliary files…"
	@rm -f $(SLIDES_DIR)/$(DOC).aux \
	        $(SLIDES_DIR)/$(DOC).bbl \
	        $(SLIDES_DIR)/$(DOC).bcf \
	        $(SLIDES_DIR)/$(DOC).blg \
	        $(SLIDES_DIR)/$(DOC).fdb_latexmk \
	        $(SLIDES_DIR)/$(DOC).fls \
	        $(SLIDES_DIR)/$(DOC).log \
	        $(SLIDES_DIR)/$(DOC).nav \
	        $(SLIDES_DIR)/$(DOC).out \
	        $(SLIDES_DIR)/$(DOC).run.xml \
	        $(SLIDES_DIR)/$(DOC).snm \
	        $(SLIDES_DIR)/$(DOC).toc \
	        $(SLIDES_DIR)/$(DOC).vrb

distclean: clean
	@echo "Removing output PDF…"
	@rm -f $(OUTPUT)

pull:
	docker pull texlive/texlive:latest-small
	$(COMPOSE) build --no-cache

open: $(OUTPUT)
	open $(OUTPUT)
