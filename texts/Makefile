help: ## Show this help
	@grep -hE '^[a-zA-Z0-9_ -]+:.*## ' $(MAKEFILE_LIST) | \
		awk -F ':.*## ' '{printf "  %-12s %s\n", $$1, $$2}'

EDITIONS = 2-lemaire 3-baehrens 4-plessis 6-vollmer
INDEXED = 4-plessis 6-vollmer
TR = ../translations

join: $(foreach d,$(EDITIONS),$(d)/INDEX.md) ## Join the page files in ../ocr into the section files of the editions

# The section files (NNN-SLUG.md) and INDEX.md of an edition are built
# from its page files and never corrected by hand: corrections go into
# ../ocr/EDITION/NNN.txt.
$(foreach d,$(EDITIONS),$(eval $(d)/INDEX.md: scripts/join.py $(wildcard ../ocr/$(d)/[0-9][0-9][0-9].txt)))
%/INDEX.md:
	uv run python scripts/join.py $*

notes: notes.md $(TR)/en/notes.md $(TR)/ja/notes.md ## Put the verses, commentaries and indexes side by side (notes.md and its translations)

iliad: iliad.md ## List the lines of the Iliad in Vollmer's margin (iliad.md)

# Derived from the files below and never corrected by hand, so it is
# rebuilt whenever they change.
COMMENTARIES = $(foreach d,$(EDITIONS),$(d)/INDEX.md $(d)/COMMENTARY.md)
notes.md: scripts/notes.py ilias.txt concordance.md $(COMMENTARIES) $(foreach d,$(INDEXED),$(d)/INDEX.tsv)
	uv run python scripts/notes.py . $@

$(TR)/%/notes.md: scripts/notes.py ilias.txt concordance.md $(COMMENTARIES) $(foreach d,$(EDITIONS),$(TR)/%/$(d)/COMMENTARY.md) $(foreach d,$(INDEXED),$(TR)/%/$(d)/INDEX.tsv)
	uv run python scripts/notes.py . $@ $*

# Derived from Vollmer's text and never corrected by hand.
iliad.md: scripts/iliad.py ilias.txt 6-vollmer/INDEX.md
	uv run python scripts/iliad.py . $@

.PHONY: help join notes iliad
