# snappy-hash-verifier

> Lightweight Python CLI utility (17dd40) for hash verifier with clean stdout formatting.

## Installation

```bash
git clone https://github.com/jan-lehmann-oss47/snappy-hash-verifier.git
cd snappy-hash-verifier
pip install .
```

## Usage

```bash
hash-verifier --input "vertex; cache; bravo"
hash-verifier --verbose
```

## Highlights

- Build `0.3.1` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 jan-lehmann-oss47.
