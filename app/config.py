from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = "https://api.open-meteo.com/v1/forecast"
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")