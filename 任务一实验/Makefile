PYTHON ?= python3

-include .env
export

INPUT ?= data/sample_10k_controlled.txt
OUTPUT ?= data/memory_snapshot.json
PROGRESS_JSONL ?= data/memory_snapshot.progress.jsonl
PARTICLES_CACHE ?= data/particles_cache.json
SEGMENT_CHECKPOINT ?= data/segment_windows.progress.jsonl
EXTRACTION_MODEL ?= GLM-4-Plus
EVAL_MODEL ?= Qwen/Qwen2.5-0.5B-Instruct
AXIOM ?= Trust and financial safety are paramount.
MAX_WORDS_PER_WINDOW ?= 1200
MAX_INPUT_WORDS ?= 20000
TIMEOUT ?= 40
MAX_RETRIES ?= 4
HARD_TIMEOUT_SEC ?= 70

.PHONY: install test smoke trinity

install:
	$(PYTHON) -m pip install -U -r requirements.txt

test:
	$(PYTHON) tests/micro_universe_suite.py

smoke:
	$(PYTHON) appraisal/evaluator.py --model-name Qwen/Qwen2.5-0.5B-Instruct

trinity:
	$(PYTHON) memory/build_trinity_cache.py \
		--input "$(INPUT)" \
		--output "$(OUTPUT)" \
		--progress-jsonl "$(PROGRESS_JSONL)" \
		--particles-cache "$(PARTICLES_CACHE)" \
		--segment-checkpoint-jsonl "$(SEGMENT_CHECKPOINT)" \
		--extraction-model "$(EXTRACTION_MODEL)" \
		--eval-model "$(EVAL_MODEL)" \
		--axiom "$(AXIOM)" \
		--max-words-per-window $(MAX_WORDS_PER_WINDOW) \
		--max-input-words $(MAX_INPUT_WORDS) \
		--timeout $(TIMEOUT) \
		--max-retries $(MAX_RETRIES) \
		--hard-timeout-sec $(HARD_TIMEOUT_SEC) \
		--force-resegment

