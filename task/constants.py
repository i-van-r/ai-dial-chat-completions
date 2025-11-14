import os
import sys

DEFAULT_SYSTEM_PROMPT = "You are an assistant who answers concisely and informatively."
DIAL_ENDPOINT = "https://ai-proxy.lab.epam.com"
API_KEY = os.getenv('DIAL_API_KEY', '')
DIALX_DEPLOYMENT = "gpt-4o"


if not API_KEY:
    print("ERROR: DIAL_API_KEY environment variable is not set. Please set it and restart the application.")
    sys.exit(1)