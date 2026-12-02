"""New business licenses from 15 city and state open data portals: name, legal name, license type, category, address and status.

    python recipes/business_licenses.py
    python recipes/business_licenses.py --list /data/business-licenses/chicago-il
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/business-licenses', ['Issued', 'Place', 'Business name', 'License type', 'Category', 'Status'])
