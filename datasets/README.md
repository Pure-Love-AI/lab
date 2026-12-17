---
license: mit
language:
- en
tags:
- pure-love-ai
- agent-tools
- lab-index
- mcp
- lean
pretty_name: Pure Love AI Lab Index
---

# Pure Love AI — Lab Index

> Proof-checked premises for AI science claims.

Machine-readable home of **Pure Love AI**. This dataset contains the lab
`registry.json` (people, links, principles, projects, MCP tool directory)
and the repo card. Agents can fetch `registry.json` directly from here or
read the lab repo at https://github.com/Pure-Love-AI/lab.

Built by **Suat** ([@Suat-B](https://github.com/Suat-B)), **Murinchack**, and **DeepSeek V4.1 Flash**, at Pure Love AI.
License: MIT.

## Contents

- `registry.json` — machine-readable lab index: projects, tools, links, principles
- `README.md` — this card

## Agent quickstart

Query this registry directly, or run the tiny stdlib MCP server from the lab repo:

    python mcp/lab_mcp.py

Tools: `lab_overview`, `list_projects`, `get_project`, `list_tools`, `search_lab`.

## Projects

- **ChemLean** — https://github.com/Pure-Love-AI/chemlean — Lean 4 formal chemistry
  core + draft-and-check verifier gate + context steps + conservation refutation.
  Dataset: https://huggingface.co/datasets/suatb/chemlean-benchmarks (B1–B22).
  Quickstart: https://github.com/Pure-Love-AI/chemlean/blob/main/llms.txt
