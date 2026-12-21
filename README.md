# lead-dedupe-toolkit

Stop contacting the same buyer three times because they enquired from
three places. This tiny, dependency-free library de-duplicates lead
records by normalised email, phone, or company-plus-contact, and merges
the duplicates instead of silently dropping data.

## Quick start

```bash
PYTHONPATH=src python3 examples/demo.py
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

```python
from lead_dedupe import dedupe

leads = [
    {"name": "Asha", "email": "Asha@Example.com", "company": "Acme"},
    {"name": "Asha K", "email": "asha@example.com", "phone": "+91 90000 00000"},
]
unique, duplicates = dedupe(leads)   # 1 unique, 1 duplicate merged in
```

Phone numbers are compared on digits only, so `+91 90000-00000` and
`919000000000` match. Merging keeps the first non-empty value per field.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for good first issues and how to run the tests.

## License

MIT. See [LICENSE](LICENSE).
