#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SYRU INFO HUNTER v1.0.0
Powered by Sayan Rhustan
"""

import argparse
import json
import sys

from syru_core.api import ApiClient, ApiError
from syru_core.colors import C, c, set_enabled
from syru_core.config import (
    VERSION, AUTHOR, BOT_HANDLE, GITHUB, DEFAULT_TIMEOUT,
    EXIT_OK, EXIT_ERROR, EXIT_INTERRUPTED,
)
from syru_core.formatters import format_num, format_tg
from syru_core.ui import banner, menu, about, spinner, footer, error, warn, info, success
from syru_core.utils import normalize_phone, save_json


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="syru",
        description="SYRU INFO HUNTER — TG + Phone + Country OSINT tool",
        epilog=f"Powered by {AUTHOR} | {GITHUB}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("--version", action="version", version=f"SYRU INFO HUNTER v{VERSION}")
    p.add_argument("--no-color", action="store_true", help="Disable colored output")
    p.add_argument("--json", action="store_true", help="Print raw JSON only")
    p.add_argument("--save", metavar="FILE", help="Save raw JSON to FILE")
    p.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT, help="API timeout (sec)")

    sp = p.add_subparsers(dest="command")

    tg = sp.add_parser("tg", help="Fetch Telegram user info")
    tg.add_argument("username", help="Telegram username (without @)")
    tg.add_argument("--phone", help="Phone number for country lookup")

    num = sp.add_parser("num", help="Fetch phone number info")
    num.add_argument("number", help="Phone number (digits)")

    hunt = sp.add_parser("hunt", help="TG → phone → country chain")
    hunt.add_argument("username", help="Telegram username (without @)")
    hunt.add_argument("--phone", help="Phone number (skip prompt)")

    sp.add_parser("menu", help="Interactive menu (default)")
    sp.add_parser("about", help="Show tool information")
    return p


def _handle_json(args, resp):
    if args.save:
        if save_json(args.save, resp):
            print(f"Saved: {args.save}", file=sys.stderr)
        else:
            print(f"Could not save: {args.save}", file=sys.stderr)
    print(json.dumps(resp, indent=2, ensure_ascii=False))


def _maybe_save(args, resp):
    if args.save:
        if save_json(args.save, resp):
            success(f"Saved to {args.save}")
        else:
            warn(f"Could not save to {args.save}")


def cmd_tg(args, client: ApiClient) -> int:
    target = args.username.lstrip("@").strip()
    if not target:
        error("Username is empty.")
        return EXIT_ERROR

    spinner(4, f"Fetching TG info for {target}")
    try:
        resp = client.fetch_tg(target)
    except ApiError as e:
        error(str(e))
        return EXIT_ERROR

    if args.json:
        _handle_json(args, resp)
        return EXIT_OK

    phone = format_tg(resp)
    _maybe_save(args, resp)

    phone_target = args.phone or phone
    if phone_target:
        digits = normalize_phone(phone_target)
        if len(digits) >= 6:
            print()
            info(f"Phone detected: {phone_target}")
            spinner(4, "Fetching country info")
            try:
                nresp = client.fetch_num(digits)
                format_num(nresp)
                _maybe_save(args, nresp)
            except ApiError as e:
                error(str(e))
        else:
            warn("Phone value looks invalid — skipped number lookup.")
    else:
        print()
        warn("Phone number not in TG response.")
        info("Use 'syru num <phone>' to look up country info.")

    footer()
    return EXIT_OK


def cmd_num(args, client: ApiClient) -> int:
    digits = normalize_phone(args.number)
    if len(digits) < 6:
        error("Invalid phone number (need at least 6 digits).")
        return EXIT_ERROR

    spinner(4, f"Fetching number info for {digits}")
    try:
        resp = client.fetch_num(digits)
    except ApiError as e:
        error(str(e))
        return EXIT_ERROR

    if args.json:
        _handle_json(args, resp)
        return EXIT_OK

    format_num(resp)
    _maybe_save(args, resp)
    footer()
    return EXIT_OK


def cmd_hunt(args, client: ApiClient) -> int:
    target = args.username.lstrip("@").strip()
    if not target:
        error("Username is empty.")
        return EXIT_ERROR

    spinner(4, f"Fetching TG info for {target}")
    try:
        tg_resp = client.fetch_tg(target)
    except ApiError as e:
        error(str(e))
        return EXIT_ERROR

    if args.json:
        _handle_json(args, tg_resp)
        return EXIT_OK

    phone = format_tg(tg_resp)
    _maybe_save(args, tg_resp)
    print()

    phone_target = args.phone or phone
    if not phone_target:
        warn("Phone not in TG response.")
        try:
            phone_target = input(c("  Enter phone (Enter to skip): ", C.YELLOW)).strip()
        except EOFError:
            phone_target = ""

    if phone_target:
        digits = normalize_phone(phone_target)
        if len(digits) >= 6:
            spinner(4, "Fetching country info")
            try:
                nresp = client.fetch_num(digits)
                format_num(nresp)
                _maybe_save(args, nresp)
            except ApiError as e:
                error(str(e))
        else:
            warn("Invalid phone — skipped.")

    footer()
    return EXIT_OK


def _interactive_menu(client: ApiClient) -> int:
    banner()
    while True:
        menu()
        try:
            ch = input(c("  Choose [0-9]: ", C.YELLOW)).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if ch == "0":
            info("Goodbye!")
            break
        elif ch == "1":
            try:
                u = input(c("  Telegram username (without @): ", C.YELLOW)).strip()
            except (EOFError, KeyboardInterrupt):
                continue
            if not u:
                warn("Empty input.")
                continue
            try:
                resp = client.fetch_tg(u.lstrip("@"))
            except ApiError as e:
                error(str(e))
                continue
            print()
            phone = format_tg(resp)
            if not phone:
                print()
                try:
                    ph = input(c("  Enter phone for country lookup (Enter to skip): ", C.YELLOW)).strip()
                except (EOFError, KeyboardInterrupt):
                    ph = ""
                phone = ph
            if phone:
                digits = normalize_phone(phone)
                if len(digits) >= 6:
                    spinner(4, "Fetching country info")
                    try:
                        nresp = client.fetch_num(digits)
                        format_num(nresp)
                    except ApiError as e:
                        error(str(e))
                else:
                    warn("Invalid phone.")
            footer()
        elif ch == "2":
            try:
                p = input(c("  Phone number (10 digits): ", C.YELLOW)).strip()
            except (EOFError, KeyboardInterrupt):
                continue
            digits = normalize_phone(p)
            if len(digits) < 6:
                warn("Invalid phone.")
                continue
            spinner(4, "Fetching number info")
            try:
                resp = client.fetch_num(digits)
                format_num(resp)
            except ApiError as e:
                error(str(e))
                continue
            footer()
        elif ch == "3":
            try:
                u = input(c("  Telegram username (without @): ", C.YELLOW)).strip()
            except (EOFError, KeyboardInterrupt):
                continue
            if not u:
                continue
            try:
                resp = client.fetch_tg(u.lstrip("@"))
                format_tg(resp)
            except ApiError as e:
                error(str(e))
                continue
            footer()
        elif ch == "9":
            about()
        else:
            warn("Invalid choice.")
    return EXIT_OK


def main() -> int:
    parser = _build_parser()
    args = parser.parse_args()

    if args.no_color:
        set_enabled(False)

    client = ApiClient(timeout=args.timeout)

    try:
        if args.command == "tg":
            return cmd_tg(args, client)
        elif args.command == "num":
            return cmd_num(args, client)
        elif args.command == "hunt":
            return cmd_hunt(args, client)
        elif args.command == "about":
            about()
            return EXIT_OK
        elif args.command == "menu" or args.command is None:
            return _interactive_menu(client)
        else:
            parser.print_help()
            return EXIT_ERROR
    except KeyboardInterrupt:
        print()
        warn("Interrupted by user.")
        return EXIT_INTERRUPTED


if __name__ == "__main__":
    sys.exit(main())
