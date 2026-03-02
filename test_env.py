import os
from dotenv import load_dotenv

load_dotenv()
print("Loaded key:", os.environ.get("GEMINI_API_KEY"))
