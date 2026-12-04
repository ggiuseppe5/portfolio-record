# Giuseppe's portfolio record: public fingerprints

This repository keeps a public, dated copy of the fingerprint of Giuseppe Giobbe's portfolio track record. The track record is shown to members on [giuseppegiobbe.com](https://giuseppegiobbe.com), under Portfolio benchmarking, Giuseppe's portfolio.

**Only fingerprints are published here, never returns, holdings or amounts.** A fingerprint (SHA-256) is one-way: it reveals nothing about the record, but any change to the record would change it.

## What each line means

`fingerprints.csv` has one line per week:

| Column | Meaning |
|---|---|
| `data_through` | The last completed trading day in the record when the line was written |
| `sha256` | The fingerprint of the file saved for that day |
| `published_at` | When this repository received it (UTC) |
| `note` | `correction` if an already published day was later corrected (the original line stays) |

Each saved day contains the fingerprint of the day before. So one fingerprint covers the whole record up to that date.

`stamps/` holds an [OpenTimestamps](https://opentimestamps.org) proof for each line. It anchors the line in the Bitcoin blockchain, so nobody, Giuseppe included, can backdate it.

## How to check

1. On the website, open Portfolio benchmarking, then Giuseppe's portfolio, then Data behind this portfolio, then Full record (JSON).
2. Find the day with the same `date` as a line's `data_through`. Its `sha256` must equal the line's `sha256`.
3. If you are given that day's file, its SHA-256 must be that fingerprint. Its `previous_sha256` must be the fingerprint of the day before, and so on back.
4. To check a timestamp, run `ots verify stamps/<date>.txt.ots`.

If a past day had to be corrected, the record says so and keeps the original. The original fingerprint published here still matches the original file.

## How it is updated

A scheduled GitHub Actions job (`.github/workflows/publish.yml`) runs every Monday. It reads the latest fingerprint from the website's public address and adds a line only when there is a new one. Nobody edits this file by hand.
