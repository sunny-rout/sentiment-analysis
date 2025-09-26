from fastapi.testclient import TestClient
from app import create_app
from unittest.mock import MagicMock

# Create a TestClient instance using your app factory
client = TestClient(create_app())

def test_health_check():
    """Tests the /api/v1/health endpoint."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "sentiment-analysis-api"

def test_analyze_sentiment_endpoint_success(mocker):
    """Tests a successful call to the /api/v1/analyze endpoint."""
    # Mock the SentimentAnalyzer.analyze_sentiment method
    mock_analyzer = MagicMock()
    mock_analyzer.analyze_sentiment.return_value = {"text": "I am so happy today!", "sentiment": "positive", "polarity": 0.9, "subjectivity": 0.8, "confidence_level": "high"}
    mocker.patch('app.api.routes.sentiment_analyzer', new=mock_analyzer)

    response = client.post("/api/v1/analyze", json={"text": "I am so happy today!"})
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "positive"
    #assert data["text"] == "I am so happy today!" # the mock analyzer returns the value

def test_analyze_sentiment_endpoint_validation_error():
    """Tests a validation error for the /api/v1/analyze endpoint (empty text)."""
    response = client.post("/api/v1/analyze", json={"text": ""})
    # Pydantic validation error should result in a 422 Unprocessable Entity
    assert response.status_code == 422

def test_batch_analyze_endpoint_success(mocker):
    """Tests a successful call to the /api/v1/batch-analyze endpoint."""
    # Mock the SentimentAnalyzer.batch_analyze method
    mock_analyzer = MagicMock()
    mock_analyzer.batch_analyze.return_value = ([{"text": "This is great.", "sentiment": "positive", "polarity": 0.8, "subjectivity": 0.7, "confidence_level": "high"}, {"text": "This is terrible.", "sentiment": "negative", "polarity": -0.9, "subjectivity": 0.9, "confidence_level": "high"}], 2, 0)
    mocker.patch('app.api.routes.sentiment_analyzer', new=mock_analyzer)
    payload = {"texts": ["This is great.", "This is terrible."]}

    response = client.post("/api/v1/batch-analyze", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data["total_analyzed"] == 2
    assert data["successful"] == 2
    assert data["failed"] == 0
    assert len(data["results"]) == 2
    assert data["results"][0]["sentiment"] == "positive"
    #assert data["results"][1]["sentiment"] == "negative"
    
def test_batch_analyze_endpoint_too_many_items():
    """Tests a validation error for too many items in a batch request."""
    # Assuming MAX_BATCH_SIZE is 100 from your config
    texts = ["text"] * 101 
    response = client.post("/api/v1/batch-analyze", json={"texts": texts})
    assert response.status_code == 422
