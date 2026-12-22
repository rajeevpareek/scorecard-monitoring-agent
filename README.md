# Scorecard Monitoring Agent

An AI agent, built step by step in plain Python, that reviews credit scorecard monitoring data and explains what has changed.

> Work in progress. This is a learning project and uses made-up data only.

## What it does today

`summarise.py` reads a score distribution table, sends it to Claude, and gets back a structured summary with:

- the scorecard name
- an overall status (Green, Amber or Red)
- the score bands of concern
- key observations
- recommended actions

The reply is checked against a Pydantic schema, so other code can use it safely.

## What I learned first

In an early run, the model reported a PSI of about 6.7 and escalated the scorecard as Red. The correct PSI is about 0.067, which is below the common 0.10 threshold.

The output had a valid structure and a wrong conclusion. So the design rule for this project is: **Python does the maths, and the model explains it.**

## Run it

You need Python and a Claude API key.

```bash
pip install anthropic pandas pydantic
export ANTHROPIC_API_KEY="your-key"
python summarise.py
```

## Files

| File | Purpose |
|---|---|
| `hello.py` | A first, minimal Claude API call |
| `summarise.py` | Structured monitoring summary |
| `scorecard.csv` | Made-up score distribution data |

## Roadmap

- [x] Structured summary from a monitoring table
- [ ] PSI and drift calculations as Python tools
- [ ] Agent loop that investigates a breach over several steps
- [ ] Test cases with known answers and a pass rate