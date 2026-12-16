.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara204 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara204 demo

grafico:
	./bin/ara204 grafico assets/grafico.svg

serve:
	./bin/ara204 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara204 grafico /tmp/ara204-grafico-check.svg
	diff assets/grafico.svg /tmp/ara204-grafico-check.svg
	./bin/ara204 demo > /dev/null
	./bin/ara204 planejar exemplo/conversa.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
