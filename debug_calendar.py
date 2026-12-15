#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.8"
# dependencies = [
#     "recurring-ical-events>=3.8.0",
# ]
# ///
import sys
import icalendar
import recurring_ical_events
from pathlib import Path

# read the calendar file and parse it
CALENDARS = Path(".")
calendar_file: Path = CALENDARS / "afvalkalender.ics"
ical_string = calendar_file.read_bytes()
a_calendar = icalendar.Calendar.from_ical(ical_string)

# request the events in a specific interval
year = int(sys.argv[1])
start_date = (year, 1, 1)
end_date = (year+1, 1, 1)
events = recurring_ical_events.of(a_calendar).between(start_date, end_date)
last_month = 0
for event in sorted(events, key=lambda e: e["DTSTART"].dt):
    start = event["DTSTART"].dt
    summary = event["SUMMARY"]
    if start.month != last_month:
        print("-", start.strftime('%B'), "-")
    print(f"{start} ({start.strftime('%A'):>9}): {summary}")
    last_month = start.month
