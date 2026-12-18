#!/usr/bin/env python3
"""The letter S on this account's contribution graph, once a month.

Each month's S fills the Monday-to-Friday rows of the month's first three full weeks:

    Mon  # # #
    Tue  # . .
    Wed  # # #
    Thu  . . #
    Fri  # # #

    python3 s.py due [days]       the S days among the last `days` (default 7, today included, India time) with no commit
    python3 s.py days FROM TO     the S days from FROM to TO (ISO dates, both included)
    python3 s.py show YEAR        the year's pattern, one row per weekday
"""
import datetime
import subprocess
import sys

S = ["###", "#..", "###", "..#", "###"]  # rows Monday to Friday; columns the month's first three full weeks
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))


def first_monday(day):
    first = day.replace(day=1)
    return first + datetime.timedelta(days=-first.weekday() % 7)


def is_s_day(day):
    if day.weekday() > 4:
        return False
    week = (day - first_monday(day)).days // 7
    return 0 <= week < 3 and S[day.weekday()][week] == "#"


def days(start, end):
    n = (end - start).days
    return [d for d in (start + datetime.timedelta(days=i) for i in range(n + 1)) if is_s_day(d)]


def committed():
    out = subprocess.run(["git", "log", "--format=%ad", "--date=short"], capture_output=True, text=True).stdout
    return set(out.split())


def due(span=7):
    today = datetime.datetime.now(IST).date()
    done = committed()
    return [d for d in days(today - datetime.timedelta(days=span - 1), today) if d.isoformat() not in done]


def show(year):
    start = datetime.date(year, 1, 1)
    start -= datetime.timedelta(days=(start.weekday() + 1) % 7)  # the graph's weeks start on Sunday
    weeks = [[start + datetime.timedelta(days=7 * w + r) for w in range(53)] for r in range(7)]
    return "\n".join("SMTWTFS"[r] + " " + "".join("#" if is_s_day(d) and d.year == year else "." for d in row)
                     for r, row in enumerate(weeks))


if __name__ == "__main__":
    cmd = sys.argv[1:2]
    if cmd == ["due"]:
        print("\n".join(d.isoformat() for d in due(int(sys.argv[2]) if len(sys.argv) > 2 else 7)))
    elif cmd == ["days"]:
        a, b = (datetime.date.fromisoformat(x) for x in sys.argv[2:4])
        print("\n".join(d.isoformat() for d in days(a, b)))
    elif cmd == ["show"]:
        print(show(int(sys.argv[2])))
    else:
        sys.exit(__doc__)
