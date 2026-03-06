import sys
import logging
import uvicorn

print("Configuring logging...")
logging.basicConfig(level=logging.DEBUG)

print("Starting import check...")
try:
    from app.main import app
    print("Import successful!")
except BaseException as e:
    print(f"Import failed: {e}")
    import traceback
    traceback.print_exc()
