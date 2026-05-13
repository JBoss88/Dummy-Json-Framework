from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL: str = os.getenv("BASE_URL","https://dummyjson.com")
DEFAULT_USERNAME: str = os.getenv("DEFAULT_USERNAME")
DEFAULT_PASSWORD: str = os.getenv("DEFAULT_PASSWORD")