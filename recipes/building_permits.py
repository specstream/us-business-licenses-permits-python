"""Building permits from 68 open data portals: permit type, work, value, owner, applicant and contractor.

    python recipes/building_permits.py
    python recipes/building_permits.py --list /data/building-permits/solar/los-angeles-ca
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/building-permits', ['Issued', 'Place', 'Permit type', 'Work', 'Value', 'Contractor'])
