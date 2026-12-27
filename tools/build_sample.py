#!/usr/bin/env python3
"""Rebuild the sample files from sample/sample-data.json.

    python3 tools/build_sample.py

What it does
  1. Embeds the sample data into index.html (the <script id="snapshot"> block).
  2. Writes sample/sample-calendar.ics, a calendar file that uses the hashtag
     system, so you can try the "Use your own calendar" button.

Only the Python standard library is needed. All sample data is fictional.
"""
import json, re, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "sample" / "sample-data.json"
PAGE = ROOT / "index.html"
ICS = ROOT / "sample" / "sample-calendar.ics"


def ics_escape(text: str) -> str:
    return (text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
                .replace("\r\n", "\n").replace("\n", "\\n"))


def fold(line: str) -> str:
    """Fold long lines at 75 characters as the iCalendar format requires."""
    out, first = [], True
    while len(line) > 74:
        out.append(line[:74] if first else " " + line[:74])
        line, first = line[74:], False
    out.append(line if first else " " + line)
    return "\r\n".join(out)


def make_ics(events):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Life in Weeks//Sample//EN",
             "CALSCALE:GREGORIAN", "X-WR-CALNAME:Life in Weeks (sample)"]
    for i, e in enumerate(events):
        start = date.fromisoformat(e["s"])
        end = date.fromisoformat(e["e"]) + timedelta(days=1)   # all-day end is exclusive
        body = (e["tag"] + ("\n" + e["d"] if e.get("d") else ""))
        lines += ["BEGIN:VEVENT", f"UID:sample-{i:03d}@life-in-weeks",
                  "DTSTAMP:20261201T000000Z",
                  f"DTSTART;VALUE=DATE:{start:%Y%m%d}", f"DTEND;VALUE=DATE:{end:%Y%m%d}",
                  "SUMMARY:" + ics_escape(e["t"])]
        if e.get("l"):
            lines.append("LOCATION:" + ics_escape(e["l"]))
        lines += ["DESCRIPTION:" + ics_escape(body), "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    events = data["events"]
    # The page does not need the build-only "tag" field.
    embedded = {**data, "events": [{k: v for k, v in e.items() if k != "tag"} for e in events]}
    blob = json.dumps(embedded, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")

    html = PAGE.read_text(encoding="utf-8")
    pattern = re.compile(r'(<script type="application/json" id="snapshot">)(.*?)(</script>)', re.S)
    if not pattern.search(html):
        sys.exit("Could not find the snapshot block in index.html")
    PAGE.write_text(pattern.sub(lambda m: m.group(1) + blob + m.group(3), html, count=1), encoding="utf-8")
    ICS.write_text(make_ics(events), encoding="utf-8", newline="")
    print(f"Embedded {len(events)} events in {PAGE.name} and wrote {ICS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
