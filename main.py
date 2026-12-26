import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("GENIMINI_API_KEY")   # значение берётся из .env