URL = https://www.thelatinlibrary.com/ilias.html
ARCHIVE = https://archive.org/download
VOLLMER = p1poetaelatinimi02baeh
BAEHRENS = poetaelatinimino34baeh
PLESSIS = italiciiliaslati00plesuoft
LEMAIRE = poetaelatinimin00unkngoog
HOMER = https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/master/data/tlg0012/tlg001/tlg0012.tlg001.perseus-grc2.xml
PDF =
CHECK_PDF = @test -n "$(PDF)" || { echo 'usage: make $@ PDF="path/to/book.pdf"'; exit 1; }
MODEL =
CHECK_MODEL = @test -n "$(MODEL)" || { echo 'usage: make $@ MODEL="vendor:model"'; exit 1; }

help: ## Show this help
	@grep -hE '^[a-zA-Z0-9_ -]+:.*## ' $(MAKEFILE_LIST) | \
		awk -F ':.*## ' '{printf "  %-12s %s\n", $$1, $$2}'
	@echo
	@echo '  PDF: the Portuguese edition (A Ilíada Latina, Coimbra University'
	@echo '       Press, 2021), e.g. make pt PDF="../tmp/book.pdf"'
	@echo '  MODEL: the LLM for check-pt, e.g. make check-pt MODEL="gpt-5.6-terra"'

all: ../tmp/ilias.txt ## Download the Latin text and extract numbered verses

text: ../texts/ilias.txt ## Add the book headings to the Latin text (texts/ilias.txt)

vollmer: ../tmp/6-vollmer/ilias.md ## Extract Vollmer's edition from the scan for reference (../tmp/6-vollmer)

baehrens: ../tmp/3-baehrens/ilias.md ## Extract Baehrens's edition from the scan for reference (../tmp/3-baehrens)

plessis: ../tmp/4-plessis/ilias.md ## Extract Plessis's edition from the scan for reference (../tmp/4-plessis)

lemaire: ../tmp/2-lemaire/ilias.md ## Extract Lemaire's edition from the scan for reference (../tmp/2-lemaire)

concordance: ../texts/concordance.md ## Build the verse concordance once (texts/concordance.md)

download: ../tmp/ilias.html ## Download the Latin text from The Latin Library

homer: ../tmp/iliad-grc.xml ## Download the Greek Iliad from Perseus (not distributed)

greek: ../tmp/greek.md ## Put the Greek lines beside the verses, for translating (not distributed)

../tmp/ilias.html:
	mkdir -p ../tmp
	curl -fsSL -o $@ $(URL)

# The Greek Iliad for reference only: Monro and Allen, 3rd ed. (Oxford,
# 1908-1920), public domain, as encoded by Perseus (CC BY-SA 4.0).  It
# stays in ../tmp/ and is not committed.
../tmp/iliad-grc.xml:
	mkdir -p ../tmp
	curl -fsSL -o $@ $(HOMER)

# Quotes the Perseus text, so it also stays in ../tmp/.
../tmp/greek.md: scripts/greek.py ../tmp/iliad-grc.xml ../texts/ilias.txt ../texts/iliad.md ../commentary/alignment.tsv ../commentary/commentary-en.tsv
	uv run python scripts/greek.py ../tmp/iliad-grc.xml ../texts $@

../tmp/ilias.txt: ../tmp/ilias.html scripts/extract.py
	uv run python scripts/extract.py $< $@

../texts/ilias.txt: ../tmp/ilias.txt ../texts/books.tsv scripts/books.py
	mkdir -p ../texts
	uv run python scripts/books.py $< ../texts/books.tsv $@

../tmp/6-$(VOLLMER).pdf:
	mkdir -p ../tmp
	curl -fsSL -o $@ $(ARCHIVE)/$(VOLLMER)/$(VOLLMER).pdf

# These extracted the editions once into texts/; the page files split from
# them (../ocr/EDITION/NNN.txt) have been corrected since and are now the
# source of ../texts/EDITION/ (texts/scripts/join.py), so the extraction
# writes to ../tmp/EDITION/ for reference only (order-only prerequisites).
../tmp/6-vollmer/ilias.md: | ../tmp/6-$(VOLLMER).pdf ../tmp/ilias.txt
	mkdir -p ../tmp/6-vollmer
	uv run python scripts/vollmer.py ../tmp/6-$(VOLLMER).pdf ../tmp/ilias.txt ../tmp/6-vollmer

../tmp/3-$(BAEHRENS).pdf:
	mkdir -p ../tmp
	curl -fsSL -o $@ $(ARCHIVE)/$(BAEHRENS)/$(BAEHRENS).pdf

../tmp/3-baehrens/ilias.md: | ../tmp/3-$(BAEHRENS).pdf ../tmp/ilias.txt
	mkdir -p ../tmp/3-baehrens
	uv run python scripts/baehrens.py ../tmp/3-$(BAEHRENS).pdf ../tmp/ilias.txt ../tmp/3-baehrens

../tmp/4-$(PLESSIS).pdf:
	mkdir -p ../tmp
	curl -fsSL -o $@ $(ARCHIVE)/$(PLESSIS)/$(PLESSIS).pdf

../tmp/4-plessis/ilias.md: | ../tmp/4-$(PLESSIS).pdf ../tmp/ilias.txt
	mkdir -p ../tmp/4-plessis
	uv run python scripts/plessis.py ../tmp/4-$(PLESSIS).pdf ../tmp/ilias.txt ../tmp/4-plessis

# The PDF of this scan has no text layer, so the OCR is read from the hOCR.
../tmp/2-$(LEMAIRE)_hocr.html:
	mkdir -p ../tmp
	curl -fsSL -o $@ $(ARCHIVE)/$(LEMAIRE)/$(LEMAIRE)_hocr.html

../tmp/2-lemaire/ilias.md: | ../tmp/2-$(LEMAIRE)_hocr.html ../tmp/ilias.txt
	mkdir -p ../tmp/2-lemaire
	uv run python scripts/lemaire.py ../tmp/2-$(LEMAIRE)_hocr.html ../tmp/ilias.txt ../tmp/2-lemaire

# Built from the texts, then corrected by hand.
../texts/concordance.md:
	mkdir -p ../tmp
	uv run python scripts/concordance.py ../texts $@ ../tmp/concordance_check.txt

pt: ../tmp/ilias.txt scripts/extract_pt.py scripts/parallel.py ## Extract numbered translation and parallel text (PDF=...)
	$(CHECK_PDF)
	uv run python scripts/extract_pt.py "$(PDF)" ../tmp/ilias_pt.txt
	uv run python scripts/parallel.py ../tmp/ilias.txt ../tmp/ilias_pt.txt ../tmp/ilias_la_pt.txt

# Not a file target: the check resumes from the saved judgments, so it is
# run again until every verse is judged.
check-pt: scripts/check_pt.py ## Check with an LLM that the translation matches the verses (MODEL=...)
	$(CHECK_MODEL)
	uv run python scripts/check_pt.py -m "$(MODEL)" ../tmp/ilias_la_pt.txt ../tmp/ilias_la_pt_check.json

parts: scripts/split_pt.py ## Split the PDF text into sections in ../tmp/parts (PDF=...)
	$(CHECK_PDF)
	uv run python scripts/split_pt.py "$(PDF)" ../tmp/parts

.PHONY: help all homer greek text vollmer baehrens plessis lemaire concordance download pt check-pt parts
