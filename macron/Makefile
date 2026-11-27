help: ## Show this help
	@grep -hE '^[a-zA-Z0-9_ -]+:.*## ' $(MAKEFILE_LIST) | \
		awk -F ':.*## ' '{printf "  %-12s %s\n", $$1, $$2}'

auto: ilias-auto.txt ## Mark the long vowels with the online macronizer (ilias-auto.txt, auto.tsv), once

text: ilias.txt ## Apply the review (REVIEW.tsv) to the output of the macronizer (ilias.txt)

# Made once: the pages of the macronizer are kept in ../tmp/macron/ and
# the output is not rebuilt while it is there.
ilias-auto.txt:
	uv run python scripts/macronize.py ../texts/ilias.txt ../tmp/macron $@ auto.tsv

# Never corrected by hand: corrections go into REVIEW.tsv.
ilias.txt: scripts/apply.py ilias-auto.txt REVIEW.tsv ../texts/ilias.txt
	uv run python scripts/apply.py ilias-auto.txt REVIEW.tsv ../texts/ilias.txt $@

.PHONY: help auto text
