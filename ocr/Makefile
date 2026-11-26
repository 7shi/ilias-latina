TESSERACT = /mnt/c/Program Files/Tesseract-OCR/tesseract.exe

DIRS := 2-lemaire 3-baehrens 4-plessis 6-vollmer
GLM_TARGETS := $(addprefix glm-ocr-,$(DIRS))
TESS_TARGETS := $(addprefix tesseract-,$(DIRS))

.PHONY: help glm-ocr tesseract $(GLM_TARGETS) $(TESS_TARGETS)

help: ## Show this help
	@grep -hE '^[a-zA-Z0-9_ -]+:.*## ' $(MAKEFILE_LIST) | \
		awk -F ':.*## ' '{printf "  %-12s %s\n", $$1, $$2}'
	@echo '  glm-ocr-<edition>:   OCR one edition, e.g. make glm-ocr-6-vollmer'
	@echo '  tesseract-<edition>: Run Tesseract on one edition, e.g. make tesseract-6-vollmer'

glm-ocr: $(GLM_TARGETS) ## OCR the page scans of every edition with an LLM (DIR/glm-ocr)

$(GLM_TARGETS): glm-ocr-%:
	mkdir -p $*/glm-ocr
	llm7shi ocr --outdir $*/glm-ocr $*/*.jpg

tesseract: $(TESS_TARGETS) ## Run Tesseract on every edition for word boxes (DIR/tesseract)

$(foreach d,$(DIRS),$(eval tesseract-$(d): $(patsubst $(d)/%.jpg,$(d)/tesseract/%.tsv,$(wildcard $(d)/*.jpg))))

.SECONDEXPANSION:

%.tsv: $$(subst /tesseract/,/,$$*).jpg
	@mkdir -p $(@D)
	"$(TESSERACT)" $< $*.raw -l lat tsv
	awk -F'\t' -v OFS='\t' \
	  'NR==1 {print "block_num","par_num","line_num","left","top","width","height","text"; next} \
	   $$1==5 && $$12~/[^ ]/ {print $$3,$$4,$$5,$$7,$$8,$$9,$$10,$$12}' $*.raw.tsv > $@
	rm $*.raw.tsv

