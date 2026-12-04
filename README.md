# US business licenses, commercial permits and building permits in Python

Python recipes for three US local government datasets, kept by [SpecStream](https://specstream.ai/data/business-licenses?src=gh-licenses-permits), the live web data engine: new business licenses from 15 city and state portals, commercial building permits of $250K and more, and building permits from 68 open data portals. Every row carries the official record it was read from. Standard library only, no key for the free sample.

| Dataset | Rows on December 2, 2026 | Period | Page |
|---|---|---|---|
| New business licenses | 235,111 | November 2025 to today | [/data/business-licenses](https://specstream.ai/data/business-licenses) |
| Commercial building permits ($250K+) | 49,107 | issued November 24, 2024 to November 18, 2026 | [/data/commercial-permits](https://specstream.ai/data/commercial-permits) |
| Building permits | 160,570 | October 2026 to today | [/data/building-permits](https://specstream.ai/data/building-permits) |

Each recipe prints its list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/us-business-licenses-permits-python
cd us-business-licenses-permits-python

python recipes/business_licenses.py          # no key, no install
python recipes/commercial_permits.py
python recipes/building_permits.py
```

```
High-dollar commercial building permits ($250K+): 49,107 rows, issued 2024-11-24 to 2026-11-18
https://specstream.ai/data/commercial-permits

Issued      Value    Permit type                            Work                  City               Contractor
2026-11-18  497635   COMMERCIAL BUILDING                    ADD                   Bethesda
...
```

Without a key, each prints the 10 newest rows. Narrow any dataset by city, state, license type, NAICS code, permit value or work type:

```bash
python find_lists.py chicago --family business-licenses
#    13,748  $   217.48  /data/business-licenses/chicago-il
#     2,038  $   100.38  /data/business-licenses/chicago-il/type/retail-food-establishment
python find_lists.py texas --family commercial-permits
#     2,798  $   107.98  /data/commercial-permits/state/texas
#     1,564  $    78.20  /data/commercial-permits/valuation/1m-plus/texas
python find_lists.py solar --family building-permits
#    24,848  $   328.48  /data/building-permits/solar/los-angeles-ca
#    13,324  $   213.24  /data/building-permits/solar/new-york-city-ny

python recipes/business_licenses.py --list /data/business-licenses/chicago-il/type/retail-food-establishment
python recipes/commercial_permits.py --list /data/commercial-permits/valuation/1m-plus/texas
python recipes/building_permits.py --list /data/building-permits/solar/los-angeles-ca
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/commercial_permits.py --list /data/commercial-permits/state/texas --rows --max-cents 0      # only prices them
python recipes/commercial_permits.py --list /data/commercial-permits/state/texas --rows --max-cents 2000 --csv texas-permits.csv
```

## A weekly feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/us-business-licenses-permits-python && SPECSTREAM_API_KEY=... python recipes/business_licenses.py --list /data/business-licenses/chicago-il --rows --new-only --max-cents 500 --csv new-chicago-licenses.csv
```

Each run takes only the rows your key has not had. A merchant services or payroll team calls each new business the week it opens; a commercial insurer or a building supplies distributor works every $1M+ project in its territory; a solar installer or roofer sees who pulled a permit near them. For alerts on any permit search, see the [permits monitor](https://specstream.ai/permits-monitor).

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/business-licenses")                        # rows, columns, period, last update
sample("/data/commercial-permits")                         # the 10 newest rows, free
find_lists("restaurant", family="business-licenses")       # sub-lists by city, type and NAICS code
rows("/data/building-permits/solar/los-angeles-ca", max_cents=0)          # only prices the rows waiting
rows("/data/commercial-permits/state/texas", max_cents=500, new_only=True)   # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. The same file also has `web_search()` and `extract()` for the live web.

## Test

```bash
python -m unittest discover -s tests -v
```

The tests run against a local fake of the API, with null and empty fields, so they need no key and spend nothing.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after, $15 at least |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |

## Links

* Business licenses: [specstream.ai/data/business-licenses](https://specstream.ai/data/business-licenses)
* Commercial permits: [specstream.ai/data/commercial-permits](https://specstream.ai/data/commercial-permits)
* Building permits: [specstream.ai/data/building-permits](https://specstream.ai/data/building-permits)
* Permits monitor: [specstream.ai/permits-monitor](https://specstream.ai/permits-monitor)
* For commercial real estate: [specstream.ai/for/commercial-real-estate](https://specstream.ai/for/commercial-real-estate)
* Every dataset: [specstream.ai/data](https://specstream.ai/data)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Related data and plans

* Open samples with DOIs: [UK new companies 2026](https://zenodo.org/records/24810777), [industrial manufacturers in 45 countries](https://zenodo.org/records/24808956) and [chain store locations across 11 countries](https://zenodo.org/records/24814024)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
