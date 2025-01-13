import os

BASE_URL = os.getenv("QA_BASE_URL", "https://staging.example.com")
API_URL = os.getenv("QA_API_URL", "https://api.staging.example.com")
TIMEOUT = int(os.getenv("QA_TIMEOUT", "10"))
