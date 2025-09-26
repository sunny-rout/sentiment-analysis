"""
Configuration settings for the Sentiment Analysis API
Centralizes all configuration to follow DRY principles
"""

from dataclasses import dataclass


@dataclass
class SentimentConfig:
    """Configuration class for sentiment analysis settings"""
    
    # Sentiment thresholds
    POSITIVE_THRESHOLD: float = 0.5
    NEGATIVE_THRESHOLD: float = -0.1
    
    # Confidence levels based on absolute polarity
    HIGH_CONFIDENCE_THRESHOLD: float = 0.5
    MEDIUM_CONFIDENCE_THRESHOLD: float = 0.2
    
    # Text processing limits
    MAX_TEXT_LENGTH: int = 5000
    MIN_TEXT_LENGTH: int = 1
    MAX_BATCH_SIZE: int = 100
    MIN_BATCH_SIZE: int = 1
    
    # Decimal precision for scores
    SCORE_PRECISION: int = 3


@dataclass
class APIConfig:
    """Configuration class for API settings"""
    
    TITLE: str = "Sentiment Analysis API"
    DESCRIPTION: str = "A RESTful API for analyzing sentiment in text reviews"
    VERSION: str = "1.0.0"
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # CORS settings
    ALLOW_ORIGINS: list = None
    ALLOW_CREDENTIALS: bool = True
    ALLOW_METHODS: list = None
    ALLOW_HEADERS: list = None
    
    def __post_init__(self):
        if self.ALLOW_ORIGINS is None:
            self.ALLOW_ORIGINS = ["*"]
        if self.ALLOW_METHODS is None:
            self.ALLOW_METHODS = ["*"]
        if self.ALLOW_HEADERS is None:
            self.ALLOW_HEADERS = ["*"]


# Global configuration instances
sentiment_config = SentimentConfig()
api_config = APIConfig()
