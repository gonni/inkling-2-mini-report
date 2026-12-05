# A week of building games with Inkling 2 Mini

Field report on using **Inkling 2 Mini** (26B MoE, NVFP4, 1M context) served by vLLM on a single **RTX PRO 5000 Blackwell 48 GB** as a game-coding model — quality, speed, cost, and a recommended hybrid setup with a frontier model.

- 한국어: [ko.html](https://gonni.github.io/inkling-2-mini-report/ko.html)
- English: [en.html](https://gonni.github.io/inkling-2-mini-report/en.html)

Key findings
1. Do not expect frontier quality (Vals Index 44 vs 69–70).
2. Contract-style prompts and harness-driven loops decide the outcome.
3. Handing whole games to an open-ended agent (opencode) was slow, low-quality and hard to monitor.
4. A hybrid (frontier model designs and judges, Inkling implements units) can cut token cost — if supervision stays small.

Both pages are generated from one source: `python3 src/build.py` (Python 3, standard library only).

Written 2026-12-05 by gonni; data collection and drafting assisted by Claude.
