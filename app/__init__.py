from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import api_config

def create_app():
    """
    Application factory function
    
    Args:
        config_class: Configuration class to use
        
    Returns:
        Flask app instance
    """
    # Create FastAPI application instance
    app = FastAPI(
        title=api_config.TITLE,
        description=api_config.DESCRIPTION,
        version=api_config.VERSION
    )
    
    # Initialize CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=api_config.ALLOW_ORIGINS,  # In production, specify actual origins
        allow_credentials=api_config.ALLOW_CREDENTIALS,
        allow_methods=api_config.ALLOW_METHODS,
        allow_headers=api_config.ALLOW_HEADERS,
    )
    
    
    # Register blueprints
    from .api.routes import api_router
    app.include_router(api_router, prefix='/api/v1')
    
    return app