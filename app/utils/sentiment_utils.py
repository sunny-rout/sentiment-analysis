from datetime import datetime
from ..config import sentiment_config
import logging


logger = logging.getLogger(__name__)

class SentimentUtils:
    """Utility class for sentiment analysis operations"""
    
    @staticmethod
    def determine_sentiment(polarity: float) -> str:
        """
        Determine sentiment category based on polarity score.
        Centralized to avoid repetition across the codebase.
        """
        if polarity > sentiment_config.POSITIVE_THRESHOLD:
            return "positive"
        elif polarity < sentiment_config.NEGATIVE_THRESHOLD:
            return "negative"
        else:
            return "neutral"
    
    @staticmethod
    def determine_confidence_level(polarity: float):
        """
        Determine confidence level based on absolute polarity value.
        Centralized to maintain consistency.
        """
        confidence = abs(polarity)
        if confidence > sentiment_config.HIGH_CONFIDENCE_THRESHOLD:
            return "high"
        elif confidence > sentiment_config.MEDIUM_CONFIDENCE_THRESHOLD:
            return "medium"
        else:
            return "low"
    
    @staticmethod
    def round_score(score: float):
        """Round score to configured precision"""
        return round(score, sentiment_config.SCORE_PRECISION)
    
    @staticmethod
    def format_sentiment_result(text: str, polarity: float, subjectivity: float):
        """
        Format sentiment analysis result consistently.
        Eliminates code duplication in result formatting.
        """
        return {
            "text": text,
            "sentiment": SentimentUtils.determine_sentiment(polarity),
            "polarity": SentimentUtils.round_score(polarity),
            "subjectivity": SentimentUtils.round_score(subjectivity),
            "confidence_level": SentimentUtils.determine_confidence_level(polarity)
        }
    
    @staticmethod
    def log_analysis_request(text: str, batch: bool = False):
        """Centralized logging for analysis requests"""
        if batch:
            logger.info(f"Batch analysis request received with {len(text)} texts")
        else:
            logger.info(f"Analysis request: '{text[:50]}{'...' if len(text) > 50 else ''}'")
    
    @staticmethod
    def get_current_timestamp():
        """Get current timestamp in ISO format"""
        return datetime.utcnow().isoformat()
