# Cue / Context

A transparent decision desk inspired by Bremers, Pabst, Parreira and Ju's *Using Social Cues to Recognize Task Failures for HRI* (arXiv:2301.11972v2, 2024).

**Live application:** https://harsh23kashyap.github.io/cue-context/

The review discusses confounding causes of social behavior and whether a reaction concerns a robot or another action. This independent extension makes the source ambiguity explicit and asks when a clarification question is worth its modeled cost. No facial videos, participants, robot deployment or learned classifier are used.

The frozen grid contains 15,552 authored probability settings. Adaptive clarification lowers exact expected loss versus calibrated immediate action in 7,032 settings and ties in 8,520. Its zero losses follow from access to the immediate action and exact knowledge of the model, not empirical superiority. Clarification accuracy and conditional independence are assumptions, not observations.

## Reproduce

Python 3.12+, Node 24; no third-party dependencies.

```sh
python3 verify_release.py
node check_browser_math.mjs
python3 -m http.server 8000 --directory site
```

`run.py` enumerates joint outcomes using rational arithmetic. `check.py` independently derives conditional risks without importing the runner. The browser's floating-point output matches every stored world's four policy metrics within 1e-10. Browser action ties use a 1e-12 tolerance, below the grid's checked metric tolerance; extremely close off-grid decisions can be treated as ties.

Read `PROTOCOL.md` for all assumptions, population and outcomes. `FROZEN.json` seals the protocol, runner, checker and first results. The complete grid is in `results/worlds.json`; there is no sampling confidence interval for an exact finite grid. The arithmetic mean over the grid is descriptive and depends on its arbitrary composition.

The application allows hypothetical inputs outside the grid, a finite walkthrough, keyboard controls, explicit cost comparisons, local notes and downloadable JSON receipts. A real study would need consented context-specific measurements and an evaluation of correlated clarification errors. This repository establishes no such real-world benefit.

Source paper: https://arxiv.org/abs/2301.11972v2 . All diagrams here are original. The source PDF and restricted BAD dataset are not redistributed. No recruitment or collaboration with the authors is implied.
