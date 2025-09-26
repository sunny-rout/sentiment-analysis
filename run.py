"""
Application Entry Point
Main script to run the Fast application with proper configuration.
"""

import uvicorn
from app import create_app
from app.config import api_config

# Create Fast application
app = create_app()


if __name__ == '__main__':
    
    print(f"Starting sentiment analysis API on {api_config.HOST}:{api_config.PORT}")
    
    uvicorn.run(
        "run:app", 
        host=api_config.HOST, 
        port=api_config.PORT,
        reload=True
    )