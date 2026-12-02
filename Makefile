.PHONY: install test evaluate gate serve
install:
	pip install -r requirements.txt
test:
	pytest -q
evaluate:
	python -m src.evaluate
gate:
	python -m src.release_gate
serve:
	uvicorn src.api:app --reload
