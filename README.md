# Advent Of Code

These are my solutions to [Advent of Code](https://adventofcode.com)

I started solving advent of code since 2024

## Project Setup

### Pre-Usage

- `uv venv .venv`
- Activate the `venv`
- `uv pip install -r requirements.txt`

### Usage

#### First time

- `cp .env.example .env`
- Authenticate at [Advent of Code](https://adventofcode.com)
- Copy `session` cookie from browser to `SESSION` in `.env`
- Set `GROQ_API_KEY` in `.env` if you want to use the LLM test input extractor

#### Generally

- `python ./config/cli.py`
- Write code in `src/<YEAR>/<DAY>/main.py`

### After usage

- Deactivate the `venv`

## Note

- `template/python.py` contains boilerplate for `src/<YEAR>/<DAY>/main.py`
- Test input extraction defaults to deterministic scraping; choose LLM in the CLI to use Groq instead
- Deterministic extraction can pick the wrong test case if AoC changes its HTML structure
