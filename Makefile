.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1878 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1878 demo
grafico:
	./bin/ara1878 grafico assets/grafico.svg
serve:
	./bin/ara1878 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1878 grafico /tmp/ara1878-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1878-grafico-check.svg
	./bin/ara1878 demo > /dev/null
	./bin/ara1878 plan exemplo/options.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
