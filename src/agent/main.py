try:
    # We will only use dotenv in development, so it's an optional dependency
    # For production, we expect environment variables to be set in the environment
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    def load_dotenv():
        # Create a no-op load_dotenv function if dotenv is not installed
        # This is just to satisfy the linter; in production, we won't call this function.
        pass
    pass

import os

from fastapi import FastAPI

# Load the environment variables
ENABLE_HEALTH_ENDPOINT = os.getenv("ENABLE_HEALTH_ENDPOINT", "false").lower() == "true"
ENABLE_TIMER_MIDDLEWARE = os.getenv("ENABLE_TIMER_MIDDLEWARE", "false").lower() == "true"
ENABLE_LOGGING_MIDDLEWARE = os.getenv("ENABLE_LOGGING_MIDDLEWARE", "false").lower() == "true"
ENABLE_LOGGING_MANAGER = os.getenv("ENABLE_LOGGING_MANAGER", "false").lower() == "true"

app = FastAPI()

__all__ = ["app"]
