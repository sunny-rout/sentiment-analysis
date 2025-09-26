import pytest
from app.services.sentiment import SentimentAnalyzer

@pytest.fixture
def analyzer():
    """Provides a SentimentAnalyzer instance for tests."""
    return SentimentAnalyzer()

def test_analyze_sentiment_positive(analyzer):
    """Tests a positive sentiment case."""
    text = "This is a wonderful and amazing product!"
    result = analyzer.analyze_sentiment(text)
    
    assert result['sentiment'] == 'positive'
    assert result['polarity'] > 0
    assert 'text' in result

def test_analyze_sentiment_negative(analyzer):
    """Tests a negative sentiment case."""
    text = "I had a terrible and awful experience."
    result = analyzer.analyze_sentiment(text)
    
    assert result['sentiment'] == 'negative'
    assert result['polarity'] < 0

def test_analyze_sentiment_neutral(analyzer):
    """Tests a neutral sentiment case."""
    text = "The product is okay, it does the job."
    result = analyzer.analyze_sentiment(text)
    
    assert result['sentiment'] == 'neutral'
    # Polarity should be between the negative and positive thresholds
    assert -0.1 < result['polarity'] <= 0.5

def test_batch_analyze(analyzer):
    """Tests the batch analysis functionality."""
    texts = ["I love it!", "I hate it."]
    results, successful, failed = analyzer.batch_analyze(texts)
    
    assert successful == 2
    assert failed == 0
    assert len(results) == 2
    assert results[0]['sentiment'] == 'positive'
    assert results[1]['sentiment'] == 'negative'
