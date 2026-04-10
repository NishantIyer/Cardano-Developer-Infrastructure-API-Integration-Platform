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
    assert payload['phase'] == '5'
    assert 'otel' in payload


def test_research_summary_contract() -> None:
    response = client.get('/internal/research-summary')
    assert response.status_code == 200
    assert response.json()['phase'] == '5'


def test_workflow_template_endpoint() -> None:
    response = client.get('/api/v1/workflows/submit-transaction')
    assert response.status_code == 200
    assert response.json()['workflow'] == 'submit-transaction'


def test_experiment_index() -> None:
    response = client.get('/internal/experiments')
    assert response.status_code == 200
    assert len(response.json()['experiments']) == 12


def test_internal_analytics() -> None:
    response = client.get('/internal/analytics')
    assert response.status_code == 200
    assert 'metrics' in response.json()
