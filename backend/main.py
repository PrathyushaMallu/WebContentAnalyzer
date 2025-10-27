# backend/main.py
import sys
import os
import logging
from fastapi import FastAPI
from src.api import routes

# Add the src directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
# Add the parent directory to the Python path to allow absolute imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Suppress specific gRPC/Google Cloud warnings
logging.basicConfig(level=logging.INFO)
logging.getLogger('google.auth.transport.requests').setLevel(logging.ERROR)
logging.getLogger('google.auth._default').setLevel(logging.ERROR)
logging.getLogger('absl').setLevel(logging.ERROR)

# Suppress webdriver-manager informational logs
logging.getLogger('WDM').setLevel(logging.WARNING)

app = FastAPI()

app.include_router(routes.router, prefix="/api")
