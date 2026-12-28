#!/usr/bin/env python3
"""Checks one line of data/last-good.txt, the last day each of the bot's jobs worked ("news: 2026-12-28").

Fails if the date is older than the last Sunday, missing or unreadable. The bot's weekly jobs run on
Sunday, and its news job every day, so on Monday every date must be from Sunday or Monday.

Run:  python3 .github/check_last_good.py "mac list"
"""

import datetime
import os
import sys
import zoneinfo

FILE = "data/last-good.txt"
NEXT = ("The last good file is still there and Lantern keeps using it. To see why the bot stopped, run this on "
        "the bot's server (it shows the bot's last 50 messages): sudo journalctl -u lantern-critical-news -n 50")


def problem(text, job, today):
    """What is wrong with this job's line, in plain words. None if it is fine."""
    days = [v.strip() for k, _, v in (n.partition(":") for n in text.splitlines()) if k.strip() == job]
    if not days:
        return f'There is no "{job}" line in {FILE}.'
    try:
        day = datetime.date.fromisoformat(days[0])
    except ValueError:
        return f'The "{job}" line in {FILE} has no readable date: "{days[0]}".'
    if day > today + datetime.timedelta(days=1):
        return f'The "{job}" date is in the future: {day}. Check the clock of the bot\'s server.'
    sunday = today - datetime.timedelta(days=today.weekday() + 1)       # the last Sunday before today
    if day < sunday:
        return f'"{job}" is too old. It last worked on {day}; it should have worked on Sunday {sunday} or later.'
    return None


def main(job):
    try:
        with open(FILE, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        text = ""
    today = datetime.datetime.now(zoneinfo.ZoneInfo("America/Toronto")).date()
    wrong = problem(text, job, today)
    message = f"{wrong} {NEXT}" if wrong else f'"{job}" is fine.'
    print(f"::error title={job}::{message}" if wrong else message)
    if os.environ.get("GITHUB_STEP_SUMMARY"):           # shown on the page the email links to
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(("❌ " if wrong else "✅ ") + message + "\n")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
