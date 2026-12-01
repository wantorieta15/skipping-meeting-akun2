# The Funniest Excuse for Skipping a Meeting

[![make.fun](https://img.shields.io/badge/make.fun-bounty-7c3aed.svg)](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry by [@wantorieta15](https://make.fun/) for the make.fun bounty
**"The Funniest Excuse for Skipping a Meeting"** ($2, free to enter).

## What it does

`main.py` (pure Python stdlib, no dependencies) writes a single line — the
funniest excuse for skipping a meeting — to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` (default `/output`). The excuse is assembled from
ordered fragments by `ExcuseText`, the destination is resolved by
`OutputTarget`, and `EntryPublisher` writes the file (mode `0644`).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
