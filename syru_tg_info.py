#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════╗
║  SYRU TG INFO - Multi Tool (TG + Number + Country)           ║
║  Powered by Sayan Rhustan                                    ║
║  API: INTELX                                                 ║
╚══════════════════════════════════════════════════════════════╝
"""

import sys
import json
import time
import requests

# ============ কনফিগারেশন ============
API_KEY   = "Intel_x"
BASE_URL  = "https://intelx-fdth.onrender.com/v1"
TIMEOUT   = 30
AUTHOR    = "Sayan Rhustan"
BOT       = "@Osint_bot_fathers_bot"

ENDPOINTS = {
    "tg":  f"{BASE_URL}/tg?key={API_KEY}&q={{q}}",
    "num": f"{BASE_URL}/num?key={API_KEY}&q={{q}}",
}

# ============ Country Flags ============
COUNTRY_FLAGS = {
    "india": "🇮🇳", "indian": "🇮🇳", "in": "🇮🇳",
    "pakistan": "🇵🇰", "pk": "🇵🇰",
    "bangladesh": "🇧🇩", "bd": "🇧🇩",
    "usa": "🇺🇸", "united states": "🇺🇸", "us": "🇺🇸",
    "uk": "🇬🇧", "united kingdom": "🇬🇧", "gb": "🇬🇧",
    "china": "🇨🇳", "cn": "🇨🇳",
    "russia": "🇷🇺", "ru": "🇷🇺",
    "uae": "🇦🇪", "united arab emirates": "🇦🇪", "ae": "🇦🇪",
    "saudi arabia": "🇸🇦", "sa": "🇸🇦",
    "nepal": "🇳🇵", "np": "🇳🇵",
    "sri lanka": "🇱🇰", "lk": "🇱🇰",
    "canada": "🇨🇦", "ca": "🇨🇦",
    "australia": "🇦🇺", "au": "🇦🇺",
    "germany": "🇩🇪", "de": "🇩🇪",
    "france": "🇫🇷", "fr": "🇫🇷",
    "italy": "🇮🇹", "it": "🇮🇹",
    "japan": "🇯🇵", "jp": "🇯🇵",
    "south korea": "🇰🇷", "kr": "🇰🇷",
    "malaysia": "🇲🇾", "my": "🇲🇾",
    "singapore": "🇸🇬", "sg": "🇸🇬",
    "indonesia": "🇮🇩", "id": "🇮🇩",
    "turkey": "🇹🇷", "tr": "🇹🇷",
    "iran": "🇮🇷", "ir": "🇮🇷",
    "iraq": "🇮🇶", "iq": "🇮🇶",
    "qatar": "🇶🇦", "qa": "🇶🇦",
    "kuwait": "🇰🇼", "kw": "🇰🇼",
}

# ============ কালার ============
class C:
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

def col(text, color):
    return f"{color}{text}{C.RESET}"

# ============ ব্যানার ============
def print_banner():
    banner = f"""
{col('╔══════════════════════════════════════════════════════════════╗', C.CYAN)}
{col('║', C.CYAN)}  {col('███████╗██╗   ██╗██████╗ ██╗   ██╗    ████████╗ ██████╗ ', C.MAGENTA)}
{col('║', C.CYAN)}  {col('██╔════╝╚██╗ ██╔╝██╔══██╗██║   ██║    ╚══██╔══╝██╔════╝ ', C.MAGENTA)}
{col('║', C.CYAN)}  {col('███████╗ ╚████╔╝ ██████╔╝██║   ██║       ██║   ██║  ███╗', C.MAGENTA)}
{col('║', C.CYAN)}  {col('╚════██║  ╚██╔╝  ██╔══██╗██║   ██║       ██║   ██║   ██║', C.MAGENTA)}
{col('║', C.CYAN)}  {col('███████║   ██║   ██║  ██║╚██████╔╝       ██║   ╚██████╔╝', C.MAGENTA)}
{col('║', C.CYAN)}  {col('╚══════╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝        ╚═╝    ╚═════╝ ', C.MAGENTA)}
{col('║', C.CYAN)}  {col('              [ TG + NUM INFO ]', C.YELLOW)}
{col('╚══════════════════════════════════════════════════════════════╝', C.CYAN)}
{col(f'  ⚡ Powered by {AUTHOR}', C.GREEN)}
{col(f'  🤖 {BOT}', C.DIM)}
"""
    print(banner)

# ============ স্পিনার ============
def spinner(seconds=5, label="Fetching data"):
    chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    end = time.time() + seconds
    i = 0
    while time.time() < end:
        sys.stdout.write(f"\r{col('  [' + chars[i % len(chars)] + f'] {label}...', C.YELLOW)}")
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    sys.stdout.write("\r" + " " * 65 + "\r")
    sys.stdout.flush()

# ============ API কল ============
def fetch_api(endpoint_key, query):
    url = ENDPOINTS[endpoint_key].format(q=query)
    try:
        r = requests.get(url, timeout=TIMEOUT)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.Timeout:
        return {"success": False, "error": "Request timed out."}
    except requests.exceptions.ConnectionError:
        return {"success": False, "error": "Connection failed."}
    except requests.exceptions.HTTPError as e:
        return {"success": False, "error": f"HTTP {e.response.status_code}"}
    except json.JSONDecodeError:
        return {"success": False, "error": "Invalid JSON."}
    except Exception as e:
        return {"success": False, "error": str(e)}

# ============ হেল্পার ============
LINE_W = 62

def sep(top=False, bottom=False):
    if top:
        print(col("  ┌" + "─" * LINE_W + "┐", C.CYAN))
    elif bottom:
        print(col("  └" + "─" * LINE_W + "┘", C.CYAN))
    else:
        print(col("  ├" + "─" * LINE_W + "┤", C.CYAN))

def row(label, value, color=C.WHITE):
    print(col(f"  │  {label:<18}: ", C.DIM) + col(str(value), color))

def section(text):
    print(col(f"  │  ━━━ {text} ━━━", C.BOLD + C.YELLOW))

def get_flag(country):
    if not country:
        return "🌍"
    return COUNTRY_FLAGS.get(str(country).strip().lower(), "🌍")

# ============ TG INFO ফরম্যাটার ============
def print_tg_info(resp):
    if not resp.get("success"):
        print(col(f"\n  ✖ Error: {resp.get('error', 'Unknown')}", C.RED))
        return

    data  = resp.get("data", {}) or {}
    brand = str(resp.get("brand", "INTELX"))
    cmd   = str(resp.get("command", "tg")).upper()
    target = str(resp.get("target", data.get("query", "N/A")))
    status_val = str(data.get("status", "N/A"))
    status_icon = "✅" if status_val.upper() == "SUCCESS" else "❌"

    sep(top=True)
    print(col(f"  │  ⚡ {brand} {cmd} INFO", C.BOLD + C.CYAN))
    print(col(f"  │  🎯 Target: {target}", C.YELLOW))
    sep()

    section("META INFO")
    row("Credits",  resp.get("credits_remaining", "N/A"), C.GREEN)
    row("Expires",  resp.get("expires_at", "N/A"), C.GREEN)
    rt = resp.get("response_time_sec", 0)
    try:
        rt_str = f"{float(rt):.3f}s"
    except (TypeError, ValueError):
        rt_str = str(rt)
    row("Response", rt_str, C.YELLOW)
    sep()

    section("USER DATA")
    row("Query",      data.get("query", "N/A"), C.YELLOW)
    row("Status",     f"{status_icon} {status_val}", C.GREEN if status_val.upper() == "SUCCESS" else C.RED)
    row("Username",   data.get("username", "N/A"), C.CYAN)
    row("User ID",    data.get("user_id", "N/A"), C.BLUE)
    row("TG ID",      data.get("tg_id", "N/A"), C.BLUE)
    row("First Name", data.get("first_name", "N/A"), C.WHITE)
    row("Last Name",  data.get("last_name", "N/A"), C.WHITE)

    # Extra fields
    known = {"query", "status", "username", "user_id", "tg_id",
             "first_name", "last_name"}
    extras = [(k, v) for k, v in data.items() if k not in known]
    if extras:
        sep()
        section("EXTRA")
        for k, v in extras:
            if isinstance(v, (dict, list)):
                v = json.dumps(v, ensure_ascii=False)
            row(str(k).replace("_", " ").title(), v, C.WHITE)

    sep(bottom=True)
    print()
    print(col(f"  ⚡ Powered by {AUTHOR}", C.GREEN + C.BOLD))
    print(col(f"  🤖 {BOT}", C.CYAN))
    print()

# ============ NUM INFO ফরম্যাটার ============
def print_num_info(resp):
    if not resp.get("success"):
        print(col(f"\n  ✖ Error: {resp.get('error', 'Unknown')}", C.RED))
        return

    data  = resp.get("data", {}) or {}
    brand = str(resp.get("brand", "INTELX"))
    cmd   = str(resp.get("command", "num")).upper()
    target = str(resp.get("target", data.get("query", "N/A")))
    status_val = str(data.get("status", resp.get("status", "SUCCESS")))
    status_icon = "✅" if status_val.upper() in ("SUCCESS", "TRUE", "OK") else "❌"

    # Country detection
    country_raw = (
        data.get("country")
        or data.get("country_name")
        or data.get("country_code")
        or data.get("location")
        or resp.get("country")
        or ""
    )
    flag = get_flag(country_raw)

    sep(top=True)
    print(col(f"  │  📞 {brand} {cmd} INFO", C.BOLD + C.CYAN))
    print(col(f"  │  🎯 Target: {target}", C.YELLOW))
    sep()

    section("NUMBER INFO")

    priority_fields = [
        ("number",       "📱 Number",       C.WHITE),
        ("mobile",       "📱 Mobile",       C.WHITE),
        ("phone",        "📱 Phone",        C.WHITE),
        ("country",      "🌍 Country",      C.GREEN),
        ("country_name", "🌍 Country",      C.GREEN),
        ("country_code", "🔢 Country Code", C.CYAN),
        ("carrier",      "📡 Carrier",      C.MAGENTA),
        ("network",      "📡 Network",      C.MAGENTA),
        ("region",       "🗺️ Region",       C.BLUE),
        ("state",        "🗺️ State",        C.BLUE),
        ("circle",       "🔢 Circle",       C.BLUE),
        ("location",     "📍 Location",     C.BLUE),
        ("timezone",     "🕐 Timezone",     C.DIM),
        ("status",       "✅ Status",       C.GREEN),
    ]

    shown = set()
    for key, label, color in priority_fields:
        if key in data and data[key] not in (None, "", "N/A"):
            value = data[key]
            if key in ("country", "country_name"):
                value = f"{value} {flag}"
            elif key == "status":
                value = f"{status_icon} {value}"
            row(label.split(" ", 1)[1], value, color)
            shown.add(key)

    if not shown:
        print(col("  │  (no fields returned)", C.DIM))

    # Extra fields
    extras = [(k, v) for k, v in data.items() if k not in shown]
    if extras:
        sep()
        section("EXTRA")
        for k, v in extras:
            if isinstance(v, (dict, list)):
                v = json.dumps(v, ensure_ascii=False)
            row(str(k).replace("_", " ").title(), v, C.WHITE)

    sep()
    section("META INFO")
    row("Credits",  resp.get("credits_remaining", "N/A"), C.GREEN)
    row("Expires",  resp.get("expires_at", "N/A"), C.GREEN)
    rt = resp.get("response_time_sec", 0)
    try:
        rt_str = f"{float(rt):.3f}s"
    except (TypeError, ValueError):
        rt_str = str(rt)
    row("Response", rt_str, C.YELLOW)

    sep(bottom=True)
    print()
    print(col(f"  ⚡ Powered by {AUTHOR}", C.GREEN + C.BOLD))
    print(col(f"  🤖 {BOT}", C.CYAN))
    print()

# ============ মেইন ============
def show_menu():
    print(col("  ╔═══════════════════════════════════════╗", C.CYAN))
    print(col("  ║  [1]  TG Info  (username/id)          ║", C.CYAN))
    print(col("  ║  [2]  Number Info  (10-digit, country)║", C.CYAN))
    print(col("  ║  [0]  Exit                            ║", C.CYAN))
    print(col("  ╚═══════════════════════════════════════╝", C.CYAN))
    print()

def run_command(cmd, target):
    """cmd = 'tg' বা 'num'"""
    print(col(f"\n  🔍 Searching {cmd.upper()} for: {target}", C.BLUE))
    spinner(seconds=5, label=f"Fetching {cmd.upper()} data")
    resp = fetch_api(cmd, target)
    if cmd == "tg":
        print_tg_info(resp)
    else:
        print_num_info(resp)

def main():
    print_banner()

    # CLI mode: python syru_tg_info.py tg username
    if len(sys.argv) >= 3:
        cmd = sys.argv[1].lower()
        target = sys.argv[2].lstrip("@").strip()
        if cmd in ("tg", "tginfo"):
            run_command("tg", target)
        elif cmd in ("num", "num3", "number"):
            run_command("num", target)
        else:
            print(col(f"  ✖ Unknown command: {cmd}", C.RED))
            print(col("  Usage: python syru_tg_info.py <tg|num> <target>", C.DIM))
        return

    # Interactive mode
    while True:
        show_menu()
        print(col("  Choose [0/1/2]: ", C.YELLOW), end="")
        choice = input().strip()

        if choice == "0":
            print(col("\n  👋 Goodbye!", C.YELLOW))
            break
        elif choice == "1":
            print(col("  Enter Telegram username/id (without @): ", C.YELLOW), end="")
            target = input().strip().lstrip("@")
            if target:
                run_command("tg", target)
        elif choice == "2":
            print(col("  Enter 10-digit mobile number: ", C.YELLOW), end="")
            target = input().strip()
            if target:
                run_command("num", target)
        else:
            print(col("  ✖ Invalid choice.", C.RED))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(col("\n\n  ⏹ Interrupted. Goodbye!", C.YELLOW))
        sys.exit(0)
