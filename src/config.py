import os
from dotenv import load_dotenv

load_dotenv()  # read .env and add entries into the process environment

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
ADK_MODEL = os.getenv("ADK_MODEL", "gemini-2.0-flash")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not set in .env")
