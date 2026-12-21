#!/usr/bin/env python3
"""Convert Unix timestamps in seconds or milliseconds to UTC and back"""
import argparse
from datetime import datetime,timedelta,timezone
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('time')
units = p.add_mutually_exclusive_group()
units.add_argument('--ms', action='store_true', help='Use milliseconds')
units.add_argument('--us', action='store_true', help='Use microseconds')
a = p.parse_args()
unit = timedelta(microseconds=1 if a.us else 1000 if a.ms else 1_000_000)
epoch = datetime(1970,1,1,tzinfo=timezone.utc)
try:
    if a.time.lstrip('-').isdigit():
        value = int(a.time)
        stamp = epoch + value * unit
        print(stamp.isoformat())
    else:
        stamp = datetime.fromisoformat(a.time.replace('Z','+00:00'))
        if stamp.tzinfo is None:
            p.error('Include an explicit offset or Z')
        print((stamp - epoch) // unit)
except (OverflowError,ValueError):
    p.error('Invalid timestamp')
