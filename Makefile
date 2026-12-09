LUALATEX := lualatex -interaction=nonstopmode -halt-on-error
VERIFY   := python3 scripts/verify_ats.py

PDFS := Lyara_MLE_CV.pdf Lyara_MLE_CV_EN.pdf Lyara_DS_CV.pdf Lyara_DS_CV_EN.pdf Lyara_MLE_CV_EU_2p.pdf

.PHONY: all mle-ru mle-en ds-ru ds-en eu-2p verify clean

all: $(PDFS)

mle-ru: Lyara_MLE_CV.pdf

mle-en: Lyara_MLE_CV_EN.pdf

ds-ru: Lyara_DS_CV.pdf

ds-en: Lyara_DS_CV_EN.pdf

eu-2p: Lyara_MLE_CV_EU_2p.pdf

%.pdf: %.tex cv_common.tex
	$(LUALATEX) $<
	$(LUALATEX) $<

verify: all
	$(VERIFY) Lyara_MLE_CV.pdf --pages 1 --nda-audit
	$(VERIFY) Lyara_MLE_CV_EN.pdf --pages 1 --nda-audit --eu-clean
	$(VERIFY) Lyara_DS_CV.pdf --pages 1 --nda-audit
	$(VERIFY) Lyara_DS_CV_EN.pdf --pages 1 --nda-audit --eu-clean
	$(VERIFY) Lyara_MLE_CV_EU_2p.pdf --pages 2 --nda-audit --eu-clean

clean:
	rm -f *.aux *.log *.out *.toc *.synctex.gz
