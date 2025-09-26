# Sentiment Analysis API

A RESTful API built with Python and FastAPI for analyzing the sentiment of text. This service determines whether a given text is positive, negative, or neutral and provides polarity, subjectivity, and confidence scores.

## Features

- **Fast & Asynchronous**: Built on FastAPI and Uvicorn for high performance.
- **Single & Batch Analysis**: Endpoints for analyzing a single piece of text or a batch of texts in one request.
- **Detailed Sentiment Scores**: Returns polarity, subjectivity, and a calculated confidence level.
- **Configurable**: Easily adjust sentiment thresholds and API settings.
- **Health Checks**: Includes a `/health` endpoint for monitoring service status.
- **Interactive Docs**: Automatic generation of interactive API documentation with Swagger UI and ReDoc.

## Technology Stack

- **Framework**: FastAPI
- **Sentiment Analysis**: TextBlob
- **Server**: Uvicorn & Gunicorn
- **Testing**: Pytest
- **Data Validation**: Pydantic

## Project Structure

```
sentiment-analysis/
├── app/
│   ├── api/
│   │   ├── models.py           # Pydantic models for request/response
│   │   └── routes.py           # API endpoint definitions
│   ├── services/
│   │   └── sentiment.py        # Core sentiment analysis logic
│   ├── config/
│   │   └── config.py           # Application configuration
|   ├── utils/
│   │   |── exceptions.py       # Handling expceptions
|   |   └── sentiment_utils.py  # Sentiment analysis operations
|   |
│   └── __init__.py             # Application factory
├── tests/
│   ├── test_api.py             # Tests for the API endpoints
│   └── test_sentiment_analyzer.py # Unit tests for the sentiment service
├── .vscode/
│   └── launch.json         # VS Code debugger configuration
├── run.py                  # Application entry point
├── requirements.txt        # Project dependencies
└── README.md               # This file
```

## Setup and Installation

### Prerequisites
- Python 3.8+
- `pip` and `venv`

### Installation Steps

1.  **Clone the repository:**
    ```sh
    git clone git@github.com:sunny-rout/sentiment-analysis.git
    cd sentiment-analysis
    ```

2.  **Create and activate a virtual environment:**
    ```sh
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

4.  **Download TextBlob Corpora (one-time setup):**
    TextBlob requires NLTK corpora. Run the following command in your terminal:
    ```sh
    python -m textblob.download_corpora
    ```

## How to Run

### Development Server

To run the application with a live-reloading development server, use the main `run.py` script:

```sh
python run.py
```

The API will be available at `http://127.0.0.1:8000`.

### Production Server

For production, it is recommended to use a process manager like Gunicorn to run multiple Uvicorn workers.

```sh
gunicorn -w 4 -k uvicorn.workers.UvicornWorker run:app --bind 0.0.0.0:8000
```

## API Usage

Once the server is running, you can access the interactive documentation:

- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

### Endpoints

All endpoints are prefixed with `/api/v1`.

#### Analyze Single Text

- **Endpoint**: `POST /api/v1/analyze`
- **Description**: Analyzes a single string of text.
- **Example `curl` request:**
  ```sh
  curl -X POST "http://127.0.0.1:8000/api/v1/analyze" \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this product! It works perfectly."}'
  ```

#### Analyze Batch of Texts

- **Endpoint**: `POST /api/v1/batch-analyze`
- **Description**: Analyzes a list of text strings.
- **Example `curl` request:**
  ```sh
  curl -X POST "http://127.0.0.1:8000/api/v1/batch-analyze" \
  -H "Content-Type: application/json" \
  -d '{"texts": ["I love sunny days.", "I hate waiting in line.", "It was okay."]}'
  ```

#### Health Check

- **Endpoint**: `GET /api/v1/health`
- **Description**: A simple health check endpoint to verify the service is running.
- **Example `curl` request:**
  ```sh
  curl http://127.0.0.1:8000/api/v1/health
  ```

## Running Tests

To run the automated test suite, navigate to the project's root directory and run Pytest.

```sh
pytest
```

## Configuration

Application settings can be modified in `app/config/config.py`. This includes:
- Sentiment thresholds for positive/negative classification.
- Confidence score boundaries.
- Text length and batch size limits.
- API metadata and CORS settings.