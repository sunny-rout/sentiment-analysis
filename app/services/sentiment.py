"""
Sentiment Analysis Service
This module contains the core sentiment analysis logic.
"""

from textblob import TextBlob
from typing import Dict, Any, List, Tuple
import logging
from ..utils.exceptions import TextProcessingError
from ..utils.sentiment_utils import SentimentUtils

logger = logging.getLogger(__name__)


class BaseSentimentAnalyzer:
    """Base class for sentiment analyzers with common functionality"""
    
    def __init__(self):
        """Initialize the analyzer"""
        self._validate_dependencies()
        logger.info(f"{self.__class__.__name__} initialized")
    
    def _validate_dependencies(self) -> None:
        """Validate that required dependencies are available"""
        try:
            # Test TextBlob functionality
            test_blob = TextBlob("test")
            _ = test_blob.sentiment
        except Exception as e:
            raise TextProcessingError(f"TextBlob initialization failed: {str(e)}")
    
    def _extract_sentiment_scores(self, text: str) -> tuple:
        """
        Extract polarity and subjectivity scores from text.
        Centralized to avoid code duplication.
        """
        try:
            blob = TextBlob(text)
            return blob.sentiment.polarity, blob.sentiment.subjectivity
        except Exception as e:
            raise TextProcessingError(f"Failed to extract sentiment scores: {str(e)}")


class SentimentAnalyzer(BaseSentimentAnalyzer):
    """Enhanced sentiment analyzer with DRY principles applied"""
    
    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Analyze sentiment of a single text.
        Simplified using utility functions.
        """
        try:
            SentimentUtils.log_analysis_request(text)
            
            # Extract sentiment scores
            polarity, subjectivity = self._extract_sentiment_scores(text)
            
            # Format and return result using utility
            result = SentimentUtils.format_sentiment_result(text, polarity, subjectivity)
            
            logger.info(f"Analysis complete - Sentiment: {result['sentiment']}")
            return result
            
        except TextProcessingError:
            raise
        except Exception as e:
            logger.error(f"Unexpected error in sentiment analysis: {str(e)}")
            raise TextProcessingError(f"Analysis failed: {str(e)}")
    
    def batch_analyze(self, texts: List[str]) -> Tuple[List[Dict[str, Any]], int, int]:
        """
        Analyze sentiment for multiple texts.
        Enhanced with better error handling and logging.
        """
        SentimentUtils.log_analysis_request(texts, batch=True)
        successful_count = 0
        failed_count = 0
        results = []
        for i, text in enumerate(texts):
            try:
                result = self.analyze_sentiment(text)
                results.append(result)
                successful_count += 1
            except Exception as e:
                # Log error but continue processing other texts
                logger.warning(f"Failed to analyze text at index {i}: {str(e)}")
                results.append({
                    "text": text,
                    "error": str(e)
                })
                failed_count += 1
        
        logger.info(f"Batch analysis complete: {successful_count}/{len(texts)} successful")
        
        return results, successful_count, failed_count
