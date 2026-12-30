"""UI helpers: banner, box drawing, spinner, menu."""
import sys
import time
from typing import Optional

from .colors import C, c
from .config import (
    AUTHOR, BOT_HANDLE, GITHUB, LINE_WIDTH, SPINNER_DELAY,
    DEFAULT_SPINNER_SEC, VERSION,
)

SPINNER_CHARS = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"


def banner() -> None:
    print(f"""
{c('╔══════════════════════════════════════════════════════════════╗', C.CYAN)}
{c('║', C.CYAN)}  {c('███████╗██╗   ██╗██████╗ ██╗   ██╗', C.MAGENTA)}  {c('██╗███╗   ██╗███████╗ ██████╗', C.MAGENTA)}
{c('║', C.CYAN)}  {c('██╔════╝╚██╗ ██╔╝██╔══██╗██║   ██║', C.MAGENTA)}  {c('██║████╗  ██║██╔════╝██╔═══██╗', C.MAGENTA)}
{c('║', C.CYAN)}  {c('███████╗ ╚████╔╝ ██████╔╝██║   ██║', C.MAGENTA)}  {c('██║██╔██╗ ██║█████╗  ██║   ██║', C.MAGENTA)}
{c('║', C.CYAN)}  {c('╚════██║  ╚██╔╝  ██╔══██╗██║   ██║', C.MAGENTA)}  {c('██║██║╚██╗██║██╔══╝  ██║   ██║', C.MAGENTA)}
{c('║', C.CYAN)}  {c('███████║   ██║   ██║  ██║╚██████╔╝', C.MAGENTA)}  {c('██║██║ ╚████║██║     ╚██████╔╝', C.MAGENTA)}
{c('║', C.CYAN)}  {c('╚══════╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝', C.MAGENTA)}  {c('╚═╝╚═╝  ╚═══╝╚═╝      ╚═════╝', C.MAGENTA)}
{c('║', C.CYAN)}  {c('          [ TG + PHONE + COUNTRY HUNTER ]', C.YELLOW)}
{c('║', C.CYAN)}  {c(f'                      v{VERSION}', C.DIM)}
{c('╚══════════════════════════════════════════════════════════════╝', C.CYAN)}
{c(f'  ⚡ Powered by {AUTHOR}', C.GREEN)}
{c(f'  🤖 {BOT_HANDLE}', C.DIM)}
{c(f'  🌐 {GITHUB}', C.DIM)}
""")


def sep(top: bool = False, bottom: bool = False) -> None:
    if top:
        print(c("  ┌" + "─" * LINE_WIDTH + "┐", C.CYAN))
    elif bottom:
        print(c("  └" + "─" * LINE_WIDTH + "┘", C.CYAN))
    else:
        print(c("  ├" + "─" * LINE_WIDTH + "┤", C.CYAN))


def row(label: str, value, color=C.WHITE) -> None:
    print(c(f"  │  {label:<16}: ", C.DIM) + c(str(value), color))


def section(text: str) -> None:
    print(c(f"  │  ━━━ {text} ━━━", C.BOLD + C.YELLOW))


def info(text: str) -> None:
    print(c(f"  ℹ  {text}", C.CYAN))


def warn(text: str) -> None:
    print(c(f"  ⚠  {text}", C.YELLOW))


def error(text: str) -> None:
    print(c(f"  ✖  {text}", C.RED))


def success(text: str) -> None:
    print(c(f"  ✅ {text}", C.GREEN))


def spinner(seconds: float = DEFAULT_SPINNER_SEC, label: str = "Fetching") -> None:
    if not sys.stdout.isatty():
        print(c(f"  … {label}...", C.YELLOW))
        return
    end = time.time() + seconds
    i = 0
    while time.time() < end:
        ch = SPINNER_CHARS[i % len(SPINNER_CHARS)]
        sys.stdout.write(f"\r{c('  [' + ch + f'] {label}...', C.YELLOW)}")
        sys.stdout.flush()
        time.sleep(SPINNER_DELAY)
        i += 1
    sys.stdout.write("\r" + " " * 70 + "\r")
    sys.stdout.flush()


def footer() -> None:
    print()
    print(c(f"  ⚡ Powered by {AUTHOR}", C.GREEN + C.BOLD))
    print(c(f"  🤖 {BOT_HANDLE}", C.CYAN))
    print()


def menu() -> None:
    print(c("  ╔═══════════════════════════════════════════════╗", C.CYAN))
    print(c("  ║  [1]  TG → Name + Number + Country            ║", C.CYAN))
    print(c("  ║  [2]  Phone Number → Country + Carrier        ║", C.CYAN))
    print(c("  ║  [3]  TG Info only (no phone lookup)          ║", C.CYAN))
    print(c("  ║  [9]  About                                   ║", C.CYAN))
    print(c("  ║  [0]  Exit                                    ║", C.CYAN))
    print(c("  ╚═══════════════════════════════════════════════╝", C.CYAN))
    print()


def about() -> None:
    banner()
    print(c("  SYRU INFO HUNTER", C.BOLD + C.CYAN))
    print(c("  Termux tool for Telegram + Phone + Country OSINT.", C.WHITE))
    print()
    print(c(f"  Author  : {AUTHOR}", C.GREEN))
    print(c(f"  GitHub  : {GITHUB}", C.CYAN))
    print(c(f"  Bot     : {BOT_HANDLE}", C.CYAN))
    print(c(f"  Version : {VERSION}", C.DIM))
    print()
    print(c("  Disclaimer: For educational and research use only.", C.DIM))
    print()
