# GitSleuth Demo

A tiny synthetic project used to test [GitSleuth](https://github.com/nummbee01/GitSleuth)
history scanning, timelines, branches, authors, and reports.

> **Everything in this repository is fake.** The commits, authors, and
> credentials are decoys for testing. No API key, token, or password here is
> valid anywhere, and none should be used as a real secret.

## Usage

Run the greeting:

```sh
python app.py
```

## Demo branches

- `main` — current code; the decoy credentials were added and later removed
- `feature/export` — adds an export helper and a fake `EXPORT_API_KEY`
- `legacy/importer` — older importer code with a fake `IMPORTER_SECRET`

## Demo tags

- `v0.1.0` — first commit
- `v0.2.0` — merge of the config check helper

## Deleted files

- `config/.env` — removed after a local setup mistake
- `docs/setup.md` — removed when setup notes became outdated

All credentials are invalid decoys.
