# Discovery reads Makefile and ci.yml for a "serve" target to infer the entry point.
.PHONY: serve test
serve:
	python -m app.serve --port 8080
test:
	pytest -q
