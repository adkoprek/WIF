SHELL := /bin/bash
.SHELLFLAGS := -euo pipefail -c
.DEFAULT_GOAL := help

MANIM ?= manim
QUALITY ?= h
FOLDER ?= animations/scenes/video1

.PHONY: help render-folder render-file clean

help:
	@printf '%s\n' \
		'Render all scene files in a folder: make render-folder FOLDER=animations/scenes/video1' \
		'Render every scene in one file:    make render-file FILE=animations/scenes/video1/example1.py' \
		'Choose quality l, m, h, p, k:      make render-folder QUALITY=h' \
		'Remove rendered videos and stills: make clean'

render-folder:
	@folder="$(abspath $(FOLDER))"; \
	[[ -d "$$folder" ]] || { echo "Scene folder not found: $(FOLDER)" >&2; exit 1; }; \
	root="$(CURDIR)"; \
	cd "$$folder"; \
	export PYTHONPATH="$$root:$${PYTHONPATH:-}"; \
	shopt -s nullglob; \
	files=( *.py ); \
	found=0; \
	for file in "$${files[@]}"; do \
		case "$$file" in __init__.py|data.py) continue ;; esac; \
		found=1; \
		echo "Rendering all scenes in $$folder/$$file"; \
		$(MANIM) render --quality "$(QUALITY)" --write_all "$$file"; \
	done; \
	(( found )) || { echo "No scene files found in $(FOLDER)" >&2; exit 1; }

render-file:
	@test -n "$(FILE)" || { echo "Usage: make render-file FILE=path/to/scene.py" >&2; exit 1; }
	@file="$(abspath $(FILE))"; \
	[[ -f "$$file" ]] || { echo "Scene file not found: $(FILE)" >&2; exit 1; }; \
	root="$(CURDIR)"; \
	cd "$$(dirname "$$file")"; \
	export PYTHONPATH="$$root:$${PYTHONPATH:-}"; \
	$(MANIM) render --quality "$(QUALITY)" --write_all "$$(basename "$$file")"

clean:
	rm -rf media