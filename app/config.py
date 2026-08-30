from dotenv import load_dotenv
import os

load_dotenv()

BRAVE_API_KEY = os.getenv("BRAVE_API_KEY")
FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")