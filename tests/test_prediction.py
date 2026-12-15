import pandas as pd
import pytest
from app import create_app

class TestConfig:
    TESTING = True
    SECRET_KEY = 'test'
    MODEL_DIR = 'models/flask_bundle'

@pytest.fixture
def app_client(tmp_path):
    class Config(TestConfig):
        DATABASE_PATH = str(tmp_path / 'prediction.db')
    app = create_app(Config)
    return app, app.test_client()

def test_feature_order_and_direct_model_match(app_client):
    app, client = app_client
    if 'linkaman_model' not in app.extensions:
        pytest.skip('Model/dependencies belum tersedia di environment ini')
    url = 'https://example.com/login'
    lf = app.extensions['linkaman_features']
    columns = app.extensions['linkaman_columns']
    model = app.extensions['linkaman_model']
    normalized = url if '://' in url else 'http://' + url
    features = lf.extract_features(normalized)
    frame = pd.DataFrame([features], columns=columns)
    expected_label = int(model.predict(frame)[0])
    expected_probability = float(model.predict_proba(frame)[0, list(model.classes_).index(1)])
    response = client.post('/api/predict', json={'url': url})
    assert response.status_code == 200
    result = response.get_json()['data']
    assert result['label'] == expected_label
    assert result['phishing_probability'] == pytest.approx(expected_probability)

def test_history_persists_and_stats_update(app_client):
    app, client = app_client
    if 'linkaman_model' not in app.extensions:
        pytest.skip('Model/dependencies belum tersedia di environment ini')
    response = client.post('/api/predict', json={'url':'https://example.com'})
    assert response.status_code == 200
    history = client.get('/api/history').get_json()
    assert history['pagination']['total'] == 1
    stats = client.get('/api/stats').get_json()['data']
    assert stats['total_scans'] == 1
