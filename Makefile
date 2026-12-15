LUALATEX := lualatex -interaction=nonstopmode -halt-on-error
VERIFY   := python3 scripts/verify_ats.py

PDFS := Lyara_MLE_CV.pdf Lyara_MLE_CV_EN.pdf

.PHONY: all ru en verify clean

all: $(PDFS)

ru: Lyara_MLE_CV.pdf

en: Lyara_MLE_CV_EN.pdf

%.pdf: %.tex cv_common.tex
	$(LUALATEX) $<
	$(LUALATEX) $<

verify: all
	$(VERIFY) Lyara_MLE_CV.pdf --pages 1 --nda-audit --markdown Lyara_MLE_CV_RU.md
	$(VERIFY) Lyara_MLE_CV_EN.pdf --pages 1 --nda-audit --eu-clean --markdown Lyara_MLE_CV_EN.md

clean:
	rm -f *.aux *.log *.out *.toc *.synctex.gz
