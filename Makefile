PY ?= python3
EP ?= context-mode
HEADLESS := $(shell command -v headless_shell || command -v chromium || true)
export PUPPETEER_EXECUTABLE_PATH ?= $(HEADLESS)
export CHROMIUM_FLAGS ?= --no-sandbox --disable-gpu --disable-dev-shm-usage

.PHONY: test build check snapshot render qa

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
	cd episodes/$(EP) && hyperframes snapshot . --at $(AT) -o ../../work/$(EP)_snap --json

render: build
	cd episodes/$(EP) && hyperframes render . -o ../../output/$(EP)-raw.mp4 --fps 30
	$(PY) scripts/finalize_reel.py output/$(EP)-raw.mp4 output/$(EP)-final.mp4 \
		--composition episodes/$(EP)/index.html \
		--captions episodes/$(EP)/assets/captions.srt --poster-time 1.5 --expect-fps 30
	$(PY) scripts/video_qa.py output/$(EP)-final.mp4

qa:
	$(PY) scripts/video_qa.py output/$(EP)-final.mp4
