import os
from pathlib import Path
from dotenv import load_dotenv

# Find project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# OPENAI_MODEL = os.getenv(
#     "OPENAI_MODEL",
#     "gpt-4.1-mini"
# )

# if not OPENAI_API_KEY:
#     raise ValueError(
#         "OPENAI_API_KEY is missing in .env file"
#     )