from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health() -> None:
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['phase'] == '5'


def test_reliability_contract() -> None:
    response = client.get('/internal/reliability')
    assert response.status_code == 200
    payload = response.json()
    assert 'slo_targets' in payload


def test_research_summary_contract() -> None:
    response = client.get('/internal/research-summary')
    assert response.status_code == 200
    payload = response.json()
    assert payload['phase'] == '5'


def test_latest_block() -> None:
    response = client.get('/v1/blocks/latest')
    assert response.status_code == 200
    payload = response.json()
    assert payload['source'] == 'mock-provider'


def test_experiment_index() -> None:
    response = client.get('/internal/experiments')
    assert response.status_code == 200
    assert len(response.json()['experiments']) == 12


def test_provider_diagnostics() -> None:
    response = client.get('/internal/provider-diagnostics')
    assert response.status_code == 200
    assert 'provider_summary' in response.json()
