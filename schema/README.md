# Listing schema

A listing on [nihongo-iryo.com](https://nihongo-iryo.com) is a JSON object. The machine-readable schema is [`listing.schema.json`](listing.schema.json). This page describes the **public** fields — the ones shown on a listing page or used in the public search index.

Internal annotation fields used while editing the directory (for example source-check notes, or “when was this profession field last reviewed”) are not part of this schema and are not included in the samples.

## Required fields

| Field | Type | Notes |
|---|---|---|
| `id` | string | Stable slug, usually `{country}-{name}` in lowercase, e.g. `nl-japan-desk-amstelland`. |
| `name_ja` | string | Display name in Japanese. |
| `name_en` | string | Display name in English. |
| `types` | string[] | One or more of: `doctor`, `other_clinician`, `dental`, `hospital`, `japan_desk`, `pharmacy`, `psychology`, `physio`, `acupuncture`, `massage`, `chiropractic`, `midwife`, `naturopathy`. |
| `country` | string | ISO 3166-1 alpha-2, e.g. `NL`. |
| `country_ja` | string | Country name in Japanese. |
| `region` | string | Region or state as used on the site. |
| `region_ja` | string | Region in Japanese. |
| `city` | string | City as used on the site. |
| `city_ja` | string | City in Japanese. |
| `address` | string | Address as published on the source, or empty when the source publishes none. |
| `website` | string | Official website, or the page used as the primary public source. |
| `languages` | string[] | ISO 639-1 codes confirmed on the source. May be empty. |
| `language_support` | string | How Japanese is offered: `staff`, `interpreter`, `both`, `japanese_national`, `welcome_stated`, or empty when that cannot be confirmed. |
| `notes_ja` | string | What was confirmed, in Japanese. Not copied marketing copy. |
| `notes_en` | string | The same confirmation, in English. |
| `source_name` | string | Short label for the source (usually the official site). |
| `source_url` | string | URL that was checked. |
| `last_checked` | string | Date the source was last checked, `YYYY-MM-DD`. |
| `lat`, `lng` | number | WGS84 coordinates. |
| `geo_precision` | string | `building`, `address`, `street`, `city`, or `none`. Use `none` when the point should not be treated as a pin on the exact site. |

## Optional fields

| Field | Type | Notes |
|---|---|---|
| `professions` | string[] | One or more of: `doctor`, `dentist`, `interpreter`, `other`, `acupuncturist`, `psychologist`, `physiotherapist`, `pharmacist`. Used in search and filters. |
| `phone` | string | Phone text as published. It may contain more than one number and a short label. |
| `instagram` | string | Official Instagram URL, only when the provider publishes one. |
| `whatsapp` | string | Official WhatsApp URL, only when the provider publishes one. |
| `line` | string | Official LINE URL, only when the provider publishes one. |

## Editorial rules that affect the data

- A listing is added only when it can be sourced (official site, or the practitioner’s own message, labelled as such with a date).
- `notes_*` record what was confirmed, not treatment effects or endorsements.
- The directory does not sell rankings. The operator’s own clinic may be listed; it is disclosed on the site and kept last in default (non-distance) lists.
