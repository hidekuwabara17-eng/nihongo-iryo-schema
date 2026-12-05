# Nihongo Iryo Map — listing schema

[Nihongo Iryo Map / にほんご医療マップ](https://nihongo-iryo.com) is a sourced directory of Japanese-speaking healthcare outside Japan. Every listing has a source URL and a last-checked date. Rankings are not sold.

This repository is a small, public slice of that work:

- the listing data schema (the fields shown on a public listing page)
- five sample entries that were already live on the site when this was written
- a validator you can run with Python 3
- the pre-publish test checklist used before a production change

It is **not** the full directory. Live counts and pages live on [nihongo-iryo.com](https://nihongo-iryo.com).

As of 6 December 2026, the live homepage and `/data/home-ja.json` showed **457 listings in 44 countries**.

## Built with Grok Bot and Grok Build

I build and ship the live site with Grok Bot and Grok Build — research, writing, tests, and deployment.

Operator: Hidekazu Kuwabara（桑原秀和）, physiotherapist (BIG) at Alter Physio & Acupuncture in Amsterdam. The operator’s own clinic is listed on the same map. In default (non-distance) lists, those clinic cards stay last.

## What’s in this repo

| Path | What it is |
|---|---|
| [`schema/listing.schema.json`](schema/listing.schema.json) | JSON Schema for one public listing |
| [`schema/README.md`](schema/README.md) | Field reference |
| [`samples/listings.sample.json`](samples/listings.sample.json) | Five live listings (NL, TH, US, SG) |
| [`scripts/validate_listings.py`](scripts/validate_listings.py) | Stdlib validator for the sample (or any) listings file |
| [`docs/PREPUBLISH_CHECKS.md`](docs/PREPUBLISH_CHECKS.md) | Smoke, regression, visual, cross-browser, localization, and accessibility checks |

```bash
python3 scripts/validate_listings.py samples/listings.sample.json
```

## What this repo does not contain

- The full listings dataset
- Private emails, patient data, or unpublished contact details
- Tokens, environment files, or deploy credentials
- Medical advice. A listing is a sourced reference, not a recommendation. Hours, fees, insurance and language support can change — check with the provider before you visit.

## License

MIT. See [LICENSE](LICENSE).
