# Travel Notes

A small Python practice project for searching sample destination notes.

## Run locally

Requires Python 3; no additional packages are needed.

```sh
python journal.py
python journal.py WUHAN
python journal.py waterfall
```

| File | Purpose |
| --- | --- |
| `notes.json` | Sample destinations and descriptions |
| `journal.py` | Case-insensitive keyword search |

## Verification

- [x] List all three notes
- [x] Match uppercase destination
- [x] Match description text
- [x] Return no results for an unknown keyword

See [pull request #1](https://github.com/JihadMamoun2002/travel-notes/pull/1). The four checks were run against matching source files in a separate practice environment on December 4, 2026.

## Project links

- [Live project page](https://jihadmamoun2002.github.io/travel-notes/)
- [Project wiki](https://github.com/JihadMamoun2002/travel-notes/wiki)
- [Version 1.0.0 release](https://github.com/JihadMamoun2002/travel-notes/releases/tag/v1.0.0)

### Reproduce the checks

```sh
python -m unittest -v
```

> The destination records are examples used to test keyword matching.

## Contributing

Open an issue, create a feature branch, test changes and submit a pull request. Sample entries are illustrative, not personal travel records.

## Attribution and license

AI-assisted internship demonstration; student review remains necessary. No open-source license has been selected.
