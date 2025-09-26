"""
FastAPI Application for Sentiment Analysis

This is the main application file that defines the REST API endpoints
for sentiment analysis using FastAPI framework.
"""

from fastapi import APIRouter, HTTPException
import logging
from ..services.sentiment import SentimentAnalyzer
from .models import TextInput, BatchTextInput, SentimentResponse, APIInfoResponse, HealthResponse, BatchSentimentResponse


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize the sentiment analyzer
sentiment_analyzer = SentimentAnalyzer()


# API Endpoints
# Create blueprint
api_router = APIRouter()

@api_router.get("/", response_model=APIInfoResponse)
async def root() -> APIInfoResponse:
    """
    Root endpoint - provides basic API information
    """
    return {
        "message": "Welcome to the Sentiment Analysis API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "analyze": "/analyze - Analyze single text",
            "batch_analyze": "/batch-analyze - Analyze multiple texts",
            "health": "/health - Health check"
        }
    }


@api_router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "sentiment-analysis-api"}


@api_router.post("/analyze", response_model=SentimentResponse)
async def analyze_sentiment(input_data: TextInput):
    """
    Analyze sentiment of a single text.
    
    Args:
        input_data (TextInput): Text input to analyze
        
    Returns:
        SentimentResponse: Sentiment analysis result
    """
    try:
        logger.info(f"Received request to analyze: '{input_data.text[:50]}...'")
        
        # Perform sentiment analysis
        result = sentiment_analyzer.analyze_sentiment(input_data.text)
        
        return SentimentResponse(**result)
        
    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Internal error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@api_router.post("/batch-analyze", response_model=BatchSentimentResponse)
async def batch_analyze_sentiment(input_data: BatchTextInput) -> BatchSentimentResponse:
    """
    Analyze sentiment of multiple texts.
    
    Args:
        input_data (BatchTextInput): List of texts to analyze
        
    Returns:
        dict: Batch analysis results
    """
    try:
        logger.info(f"Received batch request with {len(input_data.texts)} texts")
        
        # Perform batch sentiment analysis
        results, successful_count, failed_count = sentiment_analyzer.batch_analyze(input_data.texts)
        
        response = BatchSentimentResponse(
            total_analyzed=len(input_data.texts),
            successful=successful_count,
            failed=failed_count,
            results=results
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Batch analysis error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
