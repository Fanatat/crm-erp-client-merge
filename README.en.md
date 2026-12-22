<p align="right"><a href="README.md">Русский</a></p>

# CRM + ERP · client record deduplication

The Python project normalises phone numbers and emails, groups connected records, excludes shared contacts and picks the name from the newest record. It returns totals, source labels and processing statistics.

## Offline demo

```sh
python3 merge.py --demo
python3 -m unittest -v
```

The example uses synthetic contacts. Two records for one client produce a total of 400. Another group remains separate, while duplicate pages and spam are filtered out.

```sh
docker build -t crm-merge-demo .
docker run --rm --network none crm-merge-demo
docker run --rm --network none crm-merge-demo python -B -m unittest -v
```

Set `API_BASE_URL` and `API_TOKEN` in the environment to run `python3 merge.py` against the API. `MIN_AMOUNT` sets the total threshold. Use `python3 server.py` to serve the JSON locally with a 30-second cache.
