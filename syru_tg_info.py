#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════╗
║  SYRU TG INFO - Telegram User Information Tool               ║
║  Powered by Sayan Rhustan                                    ║
║  API: INTELX                                                 ║
╚══════════════════════════════════════════════════════════════╝
"""

import sys
import json
import time
import requests

# ============ কনফিগারেশন ============
API_URL = "https://intelx-fdth.onrender.com/v1/tg"
API_KEY = "Intel_x"
TIMEOUT = 30
AUTHOR = "Sayan Rhustan"

# ============ কালার কোড ============
class Colors:
    RED     = '\033[91m'
    GREEN   = '\033[92m'
    YELLOW  = '\033[93m'
    BLUE    = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN    = '\033[96m'
    WHITE   = '\033[97m'
    BOLD    = '\033[1m'
    DIM     = '\033[2m'
    RESET   = '\033[0m'

def c(text, color):
    """কালার র‍্যাপার"""
    return f"{color}{text}{Colors.RESET}"

# ============ ব্যানার ============
def print_banner():
    banner = f"""
{c('╔══════════════════════════════════════════════════════════════╗', Colors.CYAN)}
{c('║', Colors.CYAN)}  {c('███████╗██╗   ██╗██████╗ ██╗   ██╗    ████████╗ ██████╗ ', Colors.MAGENTA)}
{c('║', Colors.CYAN)}  {c('██╔════╝╚██╗ ██╔╝██╔══██╗██║   ██║    ╚══██╔══╝██╔════╝ ', Colors.MAGENTA)}
{c('║', Colors.CYAN)}  {c('███████╗ ╚████╔╝ ██████╔╝██║   ██║       ██║   ██║  ███╗', Colors.MAGENTA)}
{c('║', Colors.CYAN)}  {c('╚════██║  ╚██╔╝  ██╔══██╗██║   ██║       ██║   ██║   ██║', Colors.MAGENTA)}
{c('║', Colors.CYAN)}  {c('███████║   ██║   ██║  ██║╚██████╔╝       ██║   ╚██████╔╝', Colors.MAGENTA)}
{c('║', Colors.CYAN)}  {c('╚══════╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝        ╚═╝    ╚═════╝ ', Colors.MAGENTA)}
{c('║', Colors.CYAN)}  {c('                    [ TG INFO ]', Colors.YELLOW)}
{c('╚══════════════════════════════════════════════════════════════╝', Colors.CYAN)}
{c(f'  ⚡ Powered by {AUTHOR}', Colors.GREEN)}
{c('  🤖 @Osint_bot_fathers_bot', Colors.DIM)}
"""
    print(banner)

# ============ স্পিনার ============
def spinner(seconds=5):
    """লোডিং অ্যানিমেশন"""
    chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    end = time.time() + seconds
    i = 0
    while time.time() < end:
        sys.stdout.write(f"\r{c('  [' + chars[i % len(chars)] + '] Fetching data...', Colors.YELLOW)}")
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    sys.stdout.write("\r" + " " * 60 + "\r")
    sys.stdout.flush()

# ============ API কল ============
def fetch_tg_info(query):
    """API থেকে ডাটা আনা"""
    params = {"key": API_KEY, "q": query}
    try:
        response = requests.get(API_URL, params=params, timeout=TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        return {"success": False, "error": "Request timed out. Try again."}
    except requests.exceptions.ConnectionError:
        return {"success": False, "error": "Connection failed. Check internet."}
    except requests.exceptions.HTTPError as e:
        return {"success": False, "error": f"HTTP Error: {e.response.status_code}"}
    except json.JSONDecodeError:
        return {"success": False, "error": "Invalid JSON response from server."}
    except Exception as e:
        return {"success": False, "error": f"Unexpected error: {str(e)}"}

# ============ আউটপুট প্রিন্ট ============
def print_result(data):
    """API রেসপন্স সুন্দরভাবে দেখানো"""
    if not data.get("success"):
        print(c(f"\n  ✖ Error: {data.get('error', 'Unknown error')}", Colors.RED))
        return

    info   = data.get("data", {})
    header = data.get("brand", "INTELX")

    print(c("\n  ┌────────────────────────────────────────────────────────────┐", Colors.CYAN))
    print(c(f"  │  {header} TG INFO RESULT", Colors.BOLD + Colors.CYAN))
    print(c("  ├────────────────────────────────────────────────────────────┤", Colors.CYAN))

    fields = [
        ("Query",       info.get("query",      "N/A")),
        ("Status",      info.get("status",     "N/A")),
        ("Username",    info.get("username",   "N/A")),
        ("User ID",     info.get("user_id",    "N/A")),
        ("TG ID",       info.get("tg_id",      "N/A")),
        ("First Name",  info.get("first_name", "N/A")),
        ("Last Name",   info.get("last_name",  "N/A")),
    ]

    for label, value in fields:
        if value and value != "N/A":
            color = Colors.WHITE
            if label == "Status":
                color = Colors.GREEN if value == "SUCCESS" else Colors.RED
            print(c(f"  │  {label:<12} : ", Colors.DIM) + c(str(value), color))

    print(c("  ├────────────────────────────────────────────────────────────┤", Colors.CYAN))

    meta_fields = [
        ("Credits",    data.get("credits_remaining", "N/A")),
        ("Expires",    data.get("expires_at",        "N/A")),
        ("Response",   f"{data.get('response_time_sec', 0):.3f}s"),
        ("Powered by", data.get("powered_by",        AUTHOR)),
    ]
    for label, value in meta_fields:
        print(c(f"  │  {label:<12} : ", Colors.DIM) + c(str(value), Colors.CYAN))

    print(c("  └────────────────────────────────────────────────────────────┘", Colors.CYAN))

# ============ মেইন ============
def main():
    print_banner()

    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        print(c("  Enter Telegram username or ID (without @): ", Colors.YELLOW), end="")
        target = input().strip()

    if not target:
        print(c("  ✖ No input provided. Exiting.", Colors.RED))
        sys.exit(1)

    target = target.lstrip("@")

    print(c(f"\n  🔍 Searching for: {target}", Colors.BLUE))
    spinner(seconds=5)

    result = fetch_tg_info(target)

    if result.get("success"):
        print_result(result)
    else:
        print(c(f"\n  ✖ Failed: {result.get('error', 'Unknown')}", Colors.RED))
        print(c("  ℹ Try again later or check the username/ID.", Colors.DIM))

    print(c(f"\n  ⚡ Powered by {AUTHOR}", Colors.GREEN))
    print(c("  🤖 @Osint_bot_fathers_bot\n", Colors.DIM))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(c("\n\n  ⏹ Interrupted by user. Goodbye!", Colors.YELLOW))
        sys.exit(0)
