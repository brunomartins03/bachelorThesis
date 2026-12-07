TARGET = TCC.pdf

BIBTEX = bibtex
LATEX = latex
DVIPS = dvips
PS2PDF = ps2pdf

VERSION = 0.1.0

FIXOS_DIR = fixos
FIXOS_SOURCES = informacoes.tex fichaCatalografica.tex \
		folhaDeAprovacao.tex pacotes.tex comandos.tex setup.tex	\
		listasAutomaticas.tex indiceAutomatico.tex

FIXOS_FILES = $(addprefix $(FIXOS_DIR)/, $(FIXOS_SOURCES))

EDITAVEIS_DIR = editaveis
EDITAVEIS_SOURCES = informacoes.tex errata.tex dedicatoria.tex \
					agradecimentos.tex epigrafe.tex resumo.tex abstract.tex \
					abreviaturas.tex simbolos.tex \
					introduction.tex theoretical_framework.tex tech_support.tex methodology.tex \
					thesis_proposal.tex mapping.tex results.tex conclusion.tex current_status.tex \
					aspectosgerais.tex consideracoes.tex textoepostexto.tex \
					elementosdotexto.tex elementosdopostexto.tex \
					apendices.tex anexos.tex

EDITAVEIS_FILES = $(addprefix $(EDITAVEIS_DIR)/, $(EDITAVEIS_SOURCES))

MAIN_FILE = tcc.tex
DVI_FILE  = $(addsuffix .dvi, $(basename $(MAIN_FILE)))
AUX_FILE  = $(addsuffix .aux, $(basename $(MAIN_FILE)))
PS_FILE   = $(addsuffix .ps, $(basename $(MAIN_FILE)))
PDF_FILE  = $(addsuffix .pdf, $(basename $(MAIN_FILE)))

SOURCES = $(FIXOS_FILES) $(EDITAVEIS_FILES)

MAPPING_FILES = $(wildcard $(EDITAVEIS_DIR)/mapping_tables/*.tex) $(wildcard figuras/mapping/*.eps)
RESULTS_FILES = $(wildcard $(EDITAVEIS_DIR)/results_tables/*.tex) $(wildcard figuras/results/*.eps)

# Mermaid diagrams: ../mermaid/render.sh renders the inline sources to PDF (docker compose
# service `mermaid`); the latex/dvips chain needs EPS, with the text as outlines.
MERMAID_PDF = $(wildcard figuras/mermaid/*.pdf)
MERMAID_EPS = $(MERMAID_PDF:.pdf=.eps)

.PHONY: all clean clean-aux dist

# Build the PDF, then remove the intermediate files, so only $(TARGET) remains.
all:
	@$(MAKE) $(TARGET)
	@$(MAKE) clean-aux
     
$(TARGET): $(MAIN_FILE) $(SOURCES) $(MAPPING_FILES) $(RESULTS_FILES) bibliografia.bib $(MERMAID_EPS)
	$(LATEX) $(MAIN_FILE) $(SOURCES)
	$(BIBTEX) $(AUX_FILE)
	$(LATEX) $(MAIN_FILE) $(SOURCES)
	$(LATEX) $(MAIN_FILE) $(SOURCES)
	$(DVIPS) $(DVI_FILE)
	$(PS2PDF) $(PS_FILE) $(TARGET)

figuras/mermaid/%.eps: figuras/mermaid/%.pdf
	gs -q -dNOPAUSE -dBATCH -dSAFER -dNoOutputFonts -sDEVICE=eps2write -dEPSCrop -sOutputFile=$@ $<

# Intermediate files of the latex/bibtex/dvips chain (the PDF is kept).
clean-aux:
	rm -f *~ *.dvi *.ps *.backup *.aux *.log *.out
	rm -f *.lof *.lot *.bbl *.blg *.brf *.toc *.idx *.ilg *.ind

clean: clean-aux
	rm -f $(PDF_FILE) $(TARGET)

dist: clean
	tar vczf tcc-fga-latex-$(VERSION).tar.gz *
