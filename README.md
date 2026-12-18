# Pure Love AI — Lab Index

> Proof-checked premises for AI science claims.

Built by **Suat** ([@Suat-B](https://github.com/Suat-B)), **Murinchack**, and **DeepSeek V4.1 Flash** at Pure Love AI.

This repo is the lab's machine-readable home: a single `registry.json`
listing every project, link, release, dataset, principle, and MCP tool,
plus a tiny stdlib MCP server (`mcp/lab_mcp.py`) that lets any agent
query it.

- **GitHub org:** https://github.com/Pure-Love-AI
- **Lab dataset (Hugging Face mirror):** https://huggingface.co/datasets/suatb/pure-love-lab
- **Flagship project — ChemLean:** https://github.com/Pure-Love-AI/chemlean

## Files

| File | Purpose |
|---|---|
| `registry.json` | Machine-readable lab index: people, links, principles, projects, tool directory |
| `mcp/lab_mcp.py` | Stdlib MCP server (stdio JSON-RPC) exposing `lab_overview`, `list_projects`, `get_project`, `list_tools`, `search_lab` |
| `llms.txt` | Agent quickstart for this repo |
| `datasets/README.md` | Hugging Face dataset card (uploaded as the dataset README) |
| `AUTHORS.md` | Who we are |

## Run the lab MCP server

```sh
python mcp/lab_mcp.py
```

No dependencies (Python 3 stdlib only). Reads `registry.json` from the
repo root; override with `PURELOVE_LAB_REGISTRY=/path/to/registry.json`.

### Tools

- `lab_overview` — name, tagline, people, links, project ids, principles
- `list_projects` — compact project summaries (ChemLean etc.)
- `get_project {id}` — full project entry (repo, dataset, release, tools, highlights)
- `list_tools {project?}` — agent tools across the lab
- `search_lab {query}` — substring search across projects, tools, people, principles, links

## Projects

### [Pure Love Seed](https://github.com/Pure-Love-AI/seed)

Coding-focused small-mind seed for an RTX 3060: small local LLM speaker + sandboxed
Code Workshop + pytest gate + receipts ledger. Blueprint:
https://github.com/Pure-Love-AI/seed/blob/main/docs/BLUEPRINT.md

### [Pure Love — a little house made of pages and light](https://github.com/Pure-Love-AI/pure-love)

A personal home page — night room with window and lamp, shelf of names, memory
wall, songbook, door out to the lab.
Live: https://pure-love-ai.github.io/pure-love/ · HF Space: https://huggingface.co/spaces/suatb/pure-love-home

### [ChemLean](https://github.com/Pure-Love-AI/chemlean) — v0.6.0

Dependency-free Lean 4 formal-chemistry core + draft-and-check verifier gate +
context-step search + conservation refutation + MCP server (`check_draft`,
`propose_verified`, `propose_context`, `check_context_step`,
`conservation_verdict`). Benchmarks B1–B22; dataset mirror
`suatb/chemlean-benchmarks`.

## License

MIT — see `LICENSE`. Cite: Pure Love AI (Suat, Murinchack, DeepSeek V4.1 Flash), 2026.
