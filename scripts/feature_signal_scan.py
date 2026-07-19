#!/usr/bin/env python
import argparse
import json
from pathlib import Path


MAX_MATCHES_PER_SIGNAL = 20


SIGNALS = {
    "supabase": ["supabase", "supabase/functions", "supabase/migrations"],
    "vercel": ["vercel.json"],
    "edge_functions": ["functions", "edge function"],
    "mcp": [".mcp.json", ".mcp.json.example", "mcp"],
    "skills": [".claude/skills", "SKILL.md"],
    "modes": ["modes/"],
    "agent_docs": ["CLAUDE.md", "AGENTS.md", "GEMINI.md"],
    "ai_provider": ["openrouter", "openai-compatible", "AI_API_KEY", "AI_MODEL"],
    "scraping": ["firecrawl", "playwright", "scrape"],
    "approval": ["approval", "confidence", "human-in-the-loop", "one-tap human approval"],
}


def scan_files(repo_path: Path):
    files = []
    for path in repo_path.rglob("*"):
        if any(part in {".git", "node_modules", ".next", "dist", "build", "__pycache__", ".venv"} for part in path.parts):
            continue
        if path.is_file():
            files.append(path)
    return files


def file_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""


def collect_signal_matches(files):
    result = {}
    for signal, needles in SIGNALS.items():
        matches = []
        for file_path in files:
            normalized = str(file_path).replace("\\", "/").lower()
            text = None
            for needle in needles:
                n = needle.lower()
                if n in normalized:
                    matches.append(str(file_path))
                    break
                if file_path.suffix.lower() in {".md", ".json", ".toml", ".yaml", ".yml", ".ts", ".tsx", ".js", ".jsx", ".py"}:
                    if text is None:
                        text = file_text(file_path).lower()
                    if n in text:
                        matches.append(str(file_path))
                        break
            if len(matches) >= MAX_MATCHES_PER_SIGNAL:
                break
        result[signal] = {
            "present": bool(matches),
            "matches": matches,
        }
    return result


def summarize_patterns(signal_map):
    patterns = []
    if signal_map["supabase"]["present"] and signal_map["vercel"]["present"]:
        patterns.append("BaaS + static/web deployment pairing")
    if signal_map["skills"]["present"] and signal_map["modes"]["present"]:
        patterns.append("router skill + modes workflow")
    if signal_map["approval"]["present"]:
        patterns.append("human approval after agent judgment")
    if signal_map["scraping"]["present"] and signal_map["ai_provider"]["present"]:
        patterns.append("crawl/scrape input -> LLM structuring or analysis")
    if signal_map["agent_docs"]["present"]:
        patterns.append("repository-level agent guidance")
    return patterns


def main():
    parser = argparse.ArgumentParser(description="Scan a repository for product, AI, and workflow feature signals.")
    parser.add_argument("repo_path", help="Path to the local repository")
    parser.add_argument("--json-out", help="Optional path to save JSON output")
    args = parser.parse_args()

    repo_path = Path(args.repo_path).expanduser().resolve()
    files = scan_files(repo_path)
    signal_map = collect_signal_matches(files)

    payload_obj = {
        "repo_path": str(repo_path),
        "signal_count": sum(1 for value in signal_map.values() if value["present"]),
        "signals": signal_map,
        "pattern_hints": summarize_patterns(signal_map),
    }
    payload = json.dumps(payload_obj, ensure_ascii=False, indent=2)
    print(payload)
    if args.json_out:
        Path(args.json_out).write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
