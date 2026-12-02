"""Small utilities for the DT402 Week 2 weather example.

Each function takes a list of records of the form:
    {"date": "YYYY-MM-DD", "rain_mm": float}
"""

from datetime import date

def total_rain(records, decimals=1):
    """Return total rainfall (mm) rounded to ``decimals`` places."""
    total = sum(r["rain_mm"] for r in records)
    return round(total, decimals)


def wettest_day(records):
    """Return the date string of the record with the most rain."""

    max_rain = max(r["rain_mm"] for r in records)
    max_rain_dates = [r["date"] for r in records if r["rain_mm"] == max_rain]
    
    if len(max_rain_dates) >= 1:
        # Return the first one, but this is a design choice you could change.
        return max_rain_dates[0]
    else:
        return date.today().isoformat()  # No records, so return today's date as a default.
