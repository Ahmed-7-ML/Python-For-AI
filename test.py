import os
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv(".env")


# Get API Key
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

if not GROQ_API_KEY:
    print("Please set GROQ_API_KEY in .env file")
    exit(1)

# Use the API
headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
# Make your API calls...
