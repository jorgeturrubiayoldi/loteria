import sys
import logging
import uvicorn

# Configure logging to see everything
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    try:
        print("Importing app...")
        from app.main import app
        print("Starting server via debug script...")
        uvicorn.run(app, host="127.0.0.1", port=8000)
    except Exception as e:
        print(f"Server crashed: {e}")
        logger.exception("Server crashed")
