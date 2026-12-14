# gihir

gihir is a small Python tool for ngram freq on text strings: it reads input, reports what it finds, and exits with a clear status code.

gihir: compact text utility for ngram freq (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Install

```sh
pip install git+https://github.com/fehoz/gihir
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m gihir input.txt
```

Or from code:

```python
from main import run

status = run(["--report", "data.text"])
print(status)
```

Exit status is 0 when every string passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--quiet` | print nothing, only set the exit code |

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: Unicode normalization (NFC vs NFD) changes byte-level comparisons, and case folding is not the same as lowercasing for some scripts.

## Edge cases it handles

- Whitespace includes more than space and tab in Unicode.
- Grapheme clusters, not code points, are what users see as characters.
- A similarity ratio needs a stated denominator to be comparable.

## FAQ

**What about very large inputs?**
It streams strings where the format allows, so memory stays roughly flat.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Does it change my text strings?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Unicode normalization (NFC vs NFD) changes byte-level comparisons. Case folding is not the same as lowercasing for some scripts. Whitespace includes more than space and tab in Unicode. Grapheme clusters, not code points, are what users see as characters. A similarity ratio needs a stated denominator to be comparable. The longest common subsequence is quadratic in time without pruning.

## Example report

```
gihir: string 1: ok - Unicode normalization (NFC vs NFD) changes byte-level compar
gihir: string 2: warn - case folding is not the same as lowercasing for some scripts
gihir: string 3: ok - whitespace includes more than space and tab in Unicode
gihir: string 4: warn - grapheme clusters, not code points, are what users see as ch
gihir: string 5: ok - a similarity ratio needs a stated denominator to be comparab
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity.

## Changelog

- unreleased: initial version.
