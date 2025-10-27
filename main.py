from fastapi import FastAPI
from uvicorn import run
import logging
from src.presentation import upload

app = FastAPI()
app.include_router(upload.router)

if __name__ == "__main__":
    try:
        run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        logging.error(f"Server error: {e}")