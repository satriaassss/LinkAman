import json
import pytest
from app import create_app

class TestConfig:
    TESTING = True
    SECRET_KEY = "test"
    DATABASE_PATH = ":memory:"
    MODEL_DIR = "models/flask_bundle"

@pytest.fixture
def client(tmp_path):
    class Config(TestConfig):
        DATABASE_PATH = str(tmp_path / "test.db")
    app = create_app(Config)
    return app.test_client()

def test_dashboard_pages(client):
    for path in ("/", "/history", "/evaluation", "/about"):
        assert client.get(path).status_code == 200

def test_stats_empty(client):
    data = client.get('/api/stats').get_json()['data']
    assert data['total_scans'] == 0
    assert data['phishing_percentage'] == 0

def test_predict_requires_json(client):
    assert client.post('/api/predict', data='url=x').status_code == 415

def test_predict_empty_url(client):
    response = client.post('/api/predict', json={'url': ' '})
    assert response.status_code == 400

def test_predict_invalid_url(client):
    response = client.post('/api/predict', json={'url': 'javascript:alert(1)'})
    assert response.status_code == 422

def test_evaluation_only_reports_known_values(client):
    data = client.get('/api/evaluation').get_json()['data']
    assert data['best_model'] == 'Random Forest'
    assert data['algorithms'][0]['available'] is False
    assert data['algorithms'][2]['available'] is False
    assert data['domain_split']['confusion_matrix']['TN'] == 27029
