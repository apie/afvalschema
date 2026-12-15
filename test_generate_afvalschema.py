#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.8"
# dependencies = [
#     "recurring-ical-events>=3.8.0",
#     "pytz",
# ]
# ///
import unittest
import recurring_ical_events

from generate_afval_ical import lees_schema, gen_ical


class TestGenerateAfvalIcal(unittest.TestCase):
    def setUp(self):
        parsed_schema = lees_schema(
            {
                "24pmd": "om de week op woensdag van 2024-01-03 tot 2024-12-31",
                # GFT dec, jan, feb 1x per maand. rest van het jaar 2x.
                "24gft winter": "iedere 4 weken op dinsdag van 2024-01-09 tot 2024-03-04",
                "24gft zomer": "iedere 2 weken op dinsdag van 2024-03-05 tot 2024-12-09",
                "24gft winter2": "iedere 4 weken op dinsdag van 2024-12-10 tot 2024-12-31",
                "24rest": "iedere 4 weken op donderdag van 2024-01-18 tot 2024-12-31 behalve 2024-05-09, dat wordt 2024-05-06",
                "24papier": "iedere 4 weken op woensdag van 2024-01-24 tot 2024-12-31 behalve 2024-12-25, dat wordt 2024-12-30",
            }
        )
        calendar = gen_ical(parsed_schema)
        events = recurring_ical_events.of(calendar).all()
        self.events = [f'{event["DTSTART"].dt}: {event["SUMMARY"]}' for event in events]
        self.expected = [
            day_summary
            for day_summary in """
-
2024-01-03: Afvalkalender 24pmd
2024-01-09: Afvalkalender 24gft winter
2024-01-17: Afvalkalender 24pmd
2024-01-18: Afvalkalender 24rest
2024-01-24: Afvalkalender 24papier
2024-01-31: Afvalkalender 24pmd
-
2024-02-06: Afvalkalender 24gft winter
2024-02-14: Afvalkalender 24pmd
2024-02-15: Afvalkalender 24rest
2024-02-21: Afvalkalender 24papier
2024-02-28: Afvalkalender 24pmd
-
2024-03-05: Afvalkalender 24gft zomer
2024-03-13: Afvalkalender 24pmd
2024-03-14: Afvalkalender 24rest
2024-03-19: Afvalkalender 24gft zomer
2024-03-20: Afvalkalender 24papier
2024-03-27: Afvalkalender 24pmd
-
2024-04-02: Afvalkalender 24gft zomer
2024-04-10: Afvalkalender 24pmd
2024-04-11: Afvalkalender 24rest
2024-04-16: Afvalkalender 24gft zomer
2024-04-17: Afvalkalender 24papier
2024-04-24: Afvalkalender 24pmd
2024-04-30: Afvalkalender 24gft zomer
-
2024-05-06: Afvalkalender 24rest
2024-05-08: Afvalkalender 24pmd
2024-05-14: Afvalkalender 24gft zomer
2024-05-15: Afvalkalender 24papier
2024-05-22: Afvalkalender 24pmd
2024-05-28: Afvalkalender 24gft zomer
-
2024-06-05: Afvalkalender 24pmd
2024-06-06: Afvalkalender 24rest
2024-06-11: Afvalkalender 24gft zomer
2024-06-12: Afvalkalender 24papier
2024-06-19: Afvalkalender 24pmd
2024-06-25: Afvalkalender 24gft zomer
-
2024-07-03: Afvalkalender 24pmd
2024-07-04: Afvalkalender 24rest
2024-07-09: Afvalkalender 24gft zomer
2024-07-10: Afvalkalender 24papier
2024-07-17: Afvalkalender 24pmd
2024-07-23: Afvalkalender 24gft zomer
2024-07-31: Afvalkalender 24pmd
-
2024-08-01: Afvalkalender 24rest
2024-08-06: Afvalkalender 24gft zomer
2024-08-07: Afvalkalender 24papier
2024-08-14: Afvalkalender 24pmd
2024-08-20: Afvalkalender 24gft zomer
2024-08-28: Afvalkalender 24pmd
2024-08-29: Afvalkalender 24rest
-
2024-09-03: Afvalkalender 24gft zomer
2024-09-04: Afvalkalender 24papier
2024-09-11: Afvalkalender 24pmd
2024-09-17: Afvalkalender 24gft zomer
2024-09-25: Afvalkalender 24pmd
2024-09-26: Afvalkalender 24rest
-
2024-10-01: Afvalkalender 24gft zomer
2024-10-02: Afvalkalender 24papier
2024-10-09: Afvalkalender 24pmd
2024-10-15: Afvalkalender 24gft zomer
2024-10-23: Afvalkalender 24pmd
2024-10-24: Afvalkalender 24rest
2024-10-29: Afvalkalender 24gft zomer
2024-10-30: Afvalkalender 24papier
-
2024-11-06: Afvalkalender 24pmd
2024-11-12: Afvalkalender 24gft zomer
2024-11-20: Afvalkalender 24pmd
2024-11-21: Afvalkalender 24rest
2024-11-26: Afvalkalender 24gft zomer
2024-11-27: Afvalkalender 24papier
-
2024-12-04: Afvalkalender 24pmd
2024-12-10: Afvalkalender 24gft winter2
2024-12-18: Afvalkalender 24pmd
2024-12-19: Afvalkalender 24rest
2024-12-30: Afvalkalender 24papier
        """.strip().split(
                "\n"
            )
            if day_summary != "-"
        ]

    def test_eq(self):
        self.assertListEqual(self.events, self.expected)


if __name__ == "__main__":
    unittest.main()
