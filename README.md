# UN Crisis Voting Simulator

An early Python work in progress for a planned UN crisis voting game.

## About

This is a learning project. The current `main.py` file only defines a small country dataset and a save-file path. Running it prints nothing and does not start a game, a menu, or a voting loop.

The GitHub description talks about leading a country through crises and passing resolutions. That playable game is not in the code yet.

## Features

What exists in `main.py` today:

- A `COUNTRIES` dictionary with 10 entries: united states, Brazil, Portugal, China, Russia, France, Germany, India, Japan, and United Kingdom.
- For each country: an influence score, a set or list of values, and a tuple or list of allies.
- Imports for `random`, `json`, and `pathlib`, and a `SAVE_FILE` path of `save.json`. Those pieces are not used by any game loop yet.

There is no diplomacy flow, no resolution voting, and no printed output.

## How to run

```bash
python3 main.py
```

The command exits immediately and prints nothing.

## Example output

Running the program produces no terminal output.

## Built with

- Python 3
- Standard library only

---

[gabed5303-ops](https://github.com/gabed5303-ops)
