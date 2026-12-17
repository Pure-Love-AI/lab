# Pure Love AI — Lab MCP server

Stdlib-only (Python 3) MCP server over the lab `registry.json`.
No dependencies, no Lean needed.

```sh
python mcp/lab_mcp.py
```

Environment override: `PURELOVE_LAB_REGISTRY=/path/to/registry.json`.

## Tools

- `lab_overview` — name, tagline, people, links, projects, principles
- `list_projects` — compact summaries (id, name, repo, dataset, release)
- `get_project {id}` — full project entry (try `chemlean`)
- `list_tools {project?}` — agent tools across the lab
- `search_lab {query}` — substring search across projects, tools, people, principles, links

## Smoke test

```powershell
'{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' |
  python mcp/lab_mcp.py
```
