"""
Custom exceptions for the Sentiment Analysis API
Centralizes error handling to follow DRY principles
"""

from fastapi import HTTPException
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class SentimentAnalysisError(Exception):
    """Base exception for sentiment analysis errors"""
    
    def __init__(self, message: str, details: Optional[str] = None):
        self.message = message
        self.details = details
        super().__init__(self.message)


class TextProcessingError(SentimentAnalysisError):
    """Exception raised when text processing fails"""
    pass


class ValidationError(SentimentAnalysisError):
    """Exception raised when input validation fails"""
    pass


class APIError:
    """Centralized API error handling"""
    
    @staticmethod
    def handle_validation_error(error: Exception) -> HTTPException:
        """Handle validation errors consistently"""
        logger.error(f"Validation error: {str(error)}")
        return HTTPException(status_code=400, detail=str(error))
    
    @staticmethod
    def handle_processing_error(error: Exception) -> HTTPException:
        """Handle processing errors consistently"""
        logger.error(f"Processing error: {str(error)}")
        return HTTPException(status_code=422, detail=str(error))
    
    @staticmethod
    def handle_internal_error(error: Exception) -> HTTPException:
        """Handle internal errors consistently"""
        logger.error(f"Internal error: {str(error)}")
        return HTTPException(status_code=500, detail="Internal server error")
