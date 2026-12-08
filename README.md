# One-Shot TypeScript Prompt Formula

[![Bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/arsalive-dot/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/arsalive-dot/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)

A small program that writes out a reusable prompt formula: the text a developer
pastes to an AI coding agent to produce a clean, zero-bug TypeScript app in a
single pass.

Run `python3 main.py` and it writes the formula to `/output/entry.txt`.

The formula sets the agent's role (senior TypeScript engineer), spells out concrete
engineering constraints (strict typing with no escape hatches, explicit error
handling with typed Result types, tests, a clean build and lint gate), tells the
agent how to verify its own work and what proof to show before calling the app
shipped, and stays reusable across projects through `[APP]`, `[FEATURES]` and
`[STACK]` placeholders plus short MVP/production variants.

Built as an entry for the [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty on [make.fun](https://make.fun).
