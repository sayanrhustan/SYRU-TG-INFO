"""Configuration for SYRU INFO HUNTER."""

VERSION = "1.0.0"
AUTHOR = "Sayan Rhustan"
BOT_HANDLE = "@Osint_bot_fathers_bot"
GITHUB = "https://github.com/sayanrhustan"
GITHUB_REPO = "https://github.com/sayanrhustan/SYRU-TG-INFO"

# API
API_BASE_URL = "https://intelx-fdth.onrender.com/v1"
API_KEY = "Intel_x"
DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3
RETRY_DELAY = 1.5

ENDPOINTS = {
    "tg":  f"{API_BASE_URL}/tg?key={API_KEY}&q={{q}}",
    "num": f"{API_BASE_URL}/num?key={API_KEY}&q={{q}}",
}

# UI
LINE_WIDTH = 62
SPINNER_DELAY = 0.1
DEFAULT_SPINNER_SEC = 4

# Exit codes
EXIT_OK = 0
EXIT_ERROR = 1
EXIT_INTERRUPTED = 130
