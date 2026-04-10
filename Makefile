.PHONY: test test-integration test-gateway

test: test-integration test-gateway

test-integration:
	cd services/integration-layer && python -m pytest -q

test-gateway:
	cd services/api-gateway && python -m pytest -q
