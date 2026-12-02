"""Commercial building permits of $250K and more: value, permit type, work, address, use and contractor.

    python recipes/commercial_permits.py
    python recipes/commercial_permits.py --list /data/commercial-permits/valuation/1m-plus/texas
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/commercial-permits', ['Issued', 'Value', 'Permit type', 'Work', 'City', 'Contractor'])
