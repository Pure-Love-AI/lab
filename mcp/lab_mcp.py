#!/usr/bin/env python3
"""Pure Love AI — Lab Index MCP server (stdio, newline-delimited JSON-RPC 2.0).

A tiny, dependency-free MCP server for agents to discover the Pure Love
AI lab: projects, links, MCP tools, people, principles. It reads the
sibling `registry.json` (or PURELOVE_LAB_REGISTRY env path).

Tools:
  lab_overview   -> name, tagline, people, links, project ids
  list_projects  -> compact project summaries
  get_project    -> full project entry by id
  list_tools     -> tool directory (optionally filtered by project)
  search_lab     -> substring search across projects, tools, people

License: MIT. Pure Love AI (Suat, Murinchack, DeepSeek V4.1 Flash), 2026.
"""

import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.environ.get("PURELOVE_LAB_REGISTRY",
                          os.path.join(REPO, "registry.json"))


def load_registry():
    with open(REGISTRY, "r", encoding="utf-8") as f:
        return json.load(f)


def tool_lab_overview(args):
    r = load_registry()
    return {
        "name": r.get("name"), "tagline": r.get("tagline"),
        "updated": r.get("updated"),
        "people": [p.get("name") for p in r.get("people", [])],
        "links": r.get("links", {}),
        "projects": [{"id": p.get("id"), "name": p.get("name"),
                      "release": p.get("release"), "status": p.get("status")}
                     for p in r.get("projects", [])],
        "principles": r.get("principles", []),
    }


def tool_list_projects(args):
    r = load_registry()
    return {"projects": [
        {"id": p.get("id"), "name": p.get("name"), "status": p.get("status"),
         "summary": p.get("summary"), "repo": p.get("repo"),
         "dataset": p.get("dataset"), "release": p.get("release")}
        for p in r.get("projects", [])]}


def tool_get_project(args):
    pid = args.get("id", "")
    r = load_registry()
    for p in r.get("projects", []):
        if p.get("id") == pid:
            return p
    return {"error": f"unknown project: {pid!r}",
            "known_ids": [p.get("id") for p in r.get("projects", [])]}


def tool_list_tools(args):
    project = args.get("project")
    r = load_registry()
    tools = [t for t in r.get("tool_directory", [])
             if project is None or t.get("project") == project]
    return {"tools": tools, "count": len(tools)}


def tool_search_lab(args):
    q = str(args.get("query", "")).strip().lower()
    r = load_registry()
    if not q:
        return {"query": q, "matches": [], "note": "empty query"}
    matches = []
    for p in r.get("projects", []):
        blob = json.dumps(p).lower()
        if q in blob:
            matches.append({"kind": "project", "id": p.get("id"),
                            "name": p.get("name"), "summary": p.get("summary")})
    for t in r.get("tool_directory", []):
        if q in json.dumps(t).lower():
            matches.append({"kind": "tool", "project": t.get("project"),
                            "name": t.get("name"), "summary": t.get("summary")})
    for person in r.get("people", []):
        if q in json.dumps(person).lower():
            matches.append({"kind": "person", "name": person.get("name"),
                            "role": person.get("role")})
    for link, url in r.get("links", {}).items():
        if q in (link + " " + str(url)).lower():
            matches.append({"kind": "link", "name": link, "url": url})
    for pr in r.get("principles", []):
        if q in pr.lower():
            matches.append({"kind": "principle", "text": pr})
    return {"query": q, "matches": matches}


TOOLS = {
    "lab_overview": {
        "description": "Overview of the Pure Love AI lab: name, tagline, people, links, projects, principles.",
        "inputSchema": {"type": "object", "properties": {}},
        "handler": tool_lab_overview,
    },
    "list_projects": {
        "description": "List Pure Love AI lab projects with summaries, repos, datasets, releases.",
        "inputSchema": {"type": "object", "properties": {}},
        "handler": tool_list_projects,
    },
    "get_project": {
        "description": "Full registry entry for one project by id (e.g. 'chemlean').",
        "inputSchema": {"type": "object",
                        "properties": {"id": {"type": "string"}},
                        "required": ["id"]},
        "handler": tool_get_project,
    },
    "list_tools": {
        "description": "List agent tools across lab projects, optionally filtered by project id.",
        "inputSchema": {"type": "object",
                        "properties": {"project": {"type": "string"}}},
        "handler": tool_list_tools,
    },
    "search_lab": {
        "description": "Substring search across the lab registry (projects, tools, people, principles, links).",
        "inputSchema": {"type": "object",
                        "properties": {"query": {"type": "string"}},
                        "required": ["query"]},
        "handler": tool_search_lab,
    },
}


def handle(req):
    method = req.get("method", "")
    rid = req.get("id")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": rid, "result": {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "purelove-lab", "version": "0.1.0"}}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": rid, "result": {"tools": [
            {"name": n, "description": t["description"],
             "inputSchema": t["inputSchema"]} for n, t in TOOLS.items()]}}
    if method == "tools/call":
        params = req.get("params", {})
        name = params.get("name", "")
        args = params.get("arguments", {}) or {}
        tool = TOOLS.get(name)
        if tool is None:
            return {"jsonrpc": "2.0", "id": rid, "error": {
                "code": -32601, "message": f"unknown tool: {name}"}}
        try:
            text = json.dumps(tool["handler"](args), ensure_ascii=False)
        except Exception as e:
            text = json.dumps({"tool": name, "error": str(e)[:1000]})
        return {"jsonrpc": "2.0", "id": rid, "result": {
            "content": [{"type": "text", "text": text}]}}
    if method.startswith("notifications/"):
        return None
    return {"jsonrpc": "2.0", "id": rid, "error": {
        "code": -32601, "message": f"unknown method: {method}"}}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
