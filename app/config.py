import os
from dotenv import load_dotenv

load_dotenv()


MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

MAX_CONCURRENT_REQUESTS = 3

REQUEST_TIMEOUT = 5
MAX_RETRIES = 3