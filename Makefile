PY ?= python3
EP ?= context-mode
FPS ?= 30
HEADLESS := $(shell command -v headless_shell || command -v chromium || command -v chromium-browser || true)
ifneq ($(HEADLESS),)
export PUPPETEER_EXECUTABLE_PATH ?= $(HEADLESS)
export CHROMIUM_FLAGS ?= --no-sandbox --disable-gpu --disable-dev-shm-usage
endif

.PHONY: test build voice check snapshot sheet render qa grade swap

test:

test:
	$(PY) -m unittest discover -s tests -v

build:
	$(PY) episodes/$(EP)/build.py

voice:
	$(PY) scripts/voice_timeline.py episodes/$(EP)/script.json

check: build
	cd episodes/$(EP) && hyperframes check --json

snapshot: build
	@test -n "$(AT)" || (echo "Usage: make snapshot EP=context-mode AT=0.6,1.55,..." && exit 1)
	mkdir -p work output
	cd episodes/$(EP) && hyperframes snapshot . --at $(AT) -o ../../work/$(EP)_snap --json

sheet:
	$(PY) scripts/make_sheet.py work/$(EP)_snap work/$(EP)_sheet.jpg

render: build
	mkdir -p work output
	cd episodes/$(EP) && hyperframes render . -o ../../output/$(EP)-raw.mp4 --fps $(FPS)
	$(PY) scripts/finalize_reel.py output/$(EP)-raw.mp4 output/$(EP)-final.mp4 \
		--composition episodes/$(EP)/index.html \
		--captions episodes/$(EP)/assets/captions.srt --poster-time 1.5 --expect-fps $(FPS)
	$(PY) scripts/video_qa.py output/$(EP)-final.mp4 --expect-fps $(FPS)

qa:
	$(PY) scripts/video_qa.py output/$(EP)-final.mp4

grade:
	$(PY) scripts/motion_grade.py output/$(EP)-final.mp4 --episode episodes/$(EP)

swap:
	$(PY) scripts/swap_character.py --auto $(if $(HANDLE),--handle $(HANDLE),) $(if $(NAME),--name $(NAME),)
