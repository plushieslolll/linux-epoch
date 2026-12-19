#!/usr/bin/env python3
"""Convert Unix timestamps in seconds or milliseconds to UTC and back"""
import argparse
from datetime import datetime,timedelta,timezone
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('time')
p.add_argument('--ms',action='store_true')
a = p.parse_args()
epoch = datetime(1970,1,1,tzinfo=timezone.utc)
try:
    if a.time.lstrip('-').isdigit():
        value = int(a.time)
        stamp = epoch + timedelta(milliseconds=value) if a.ms else epoch + timedelta(seconds=value)
        print(stamp.isoformat())
    else:
        stamp = datetime.fromisoformat(a.time.replace('Z','+00:00'))
        if stamp.tzinfo is None:
            p.error('Include an explicit offset or Z')
        print((stamp-epoch)//timedelta(milliseconds=1 if a.ms else 1000))
except (OverflowError,ValueError):
    p.error('Invalid timestamp')
