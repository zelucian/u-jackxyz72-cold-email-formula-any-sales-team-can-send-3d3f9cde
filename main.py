#!/usr/bin/env python3
"""Cold email formula any sales team can send.

Writes one reusable, copy-paste-ready cold email formula to
/output/entry.txt (and prints it, so local runs work too).
"""
import os

ENTRY = """COLD EMAIL FORMULA - swap the [brackets], works for any product

SUBJECT (pick 1):
1. [First name], saw [Company]'s [new hire/launch]
2. How [peer company] cut [pain] in [timeframe]
3. Still [painful task] by hand?
4. [number] [metric] for [Company]?

OPENER:
Hi [First name] - saw [trigger: e.g. 3 new hires / a new launch]. That usually makes [pain: e.g. onboarding time] bite within [timeframe].

BRIDGE:
We help [peer type] get [result] without [usual hassle]; [peer company] got [proof: e.g. 30% lower cost] in [timeframe].

CTA (only ask):
Reply "send" and I'll share a 2-slide teardown for [Company] - no call needed.

- [Your name], [your role]

P.S. Wrong person? Point me to who owns [pain area] and I'll close the loop.

FOLLOW-UP (day 3, same thread):
[First name], want the [peer company] breakdown, or park this till [next quarter/trigger]? Either answer helps.

BREAKUP (day 7):
Closing this out, [First name]. If [pain] resurfaces, reply "reopen" anytime."""


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass  # local run without /output permission: stdout already has it


if __name__ == "__main__":
    main()
