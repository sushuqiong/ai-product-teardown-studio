#!/usr/bin/env python
import argparse
import json
from pathlib import Path


MAX_FILES = 5000


def safe_walk_files(root: Path):
    count = 0
    for path in root.rglob("*"):
        if any(part in {".git", "node_modules", ".next", "dist", "build", "__pycache__", ".venv"} for part in path.parts):
            continue
        yield path
        count += 1
        if count >= MAX_FILES:
            break


def detect_languages(files):
    suffix_map = {
        ".py": "Python",
        ".ts": "TypeScript",
        ".tsx": "TypeScript/TSX",
        ".js": "JavaScript",
        ".jsx": "JavaScript/JSX",
        ".go": "Go",
        ".rs": "Rust",
        ".java": "Java",
        ".kt": "Kotlin",
        ".rb": "Ruby",
        ".php": "PHP",
        ".sql": "SQL",
        ".md": "Markdown",
        ".yaml": "YAML",
        ".yml": "YAML",
        ".toml": "TOML",
    }
    hits = []
    for f in files:
        language = suffix_map.get(f.suffix.lower())
        if language:
            hits.append(language)
    return sorted(set(hits))


def path_exists(root: Path, relative: str) -> bool:
    return (root / relative).exists()


def collect_frameworks(root: Path, top_names):
    frameworks = []
    deployment = []
    storage = []

    if "package.json" in top_names:
        frameworks.append("Node.js package")
    if path_exists(root, "vite.config.ts") or path_exists(root, "vite.config.js"):
        frameworks.append("Vite")
    if path_exists(root, "next.config.js") or path_exists(root, "next.config.ts"):
        frameworks.append("Next.js")
    if path_exists(root, "tailwind.config.ts") or path_exists(root, "tailwind.config.js"):
        frameworks.append("Tailwind CSS")
    if path_exists(root, "components.json"):
        frameworks.append("shadcn/ui style component setup")

    if path_exists(root, "supabase"):
        storage.append("Supabase")
    if path_exists(root, "vercel.json"):
        deployment.append("Vercel")
    if path_exists(root, ".mcp.json") or path_exists(root, ".mcp.json.example"):
        deployment.append("MCP config present")

    return sorted(set(frameworks)), sorted(set(deployment)), sorted(set(storage))


def classify_repo(root: Path, file_paths):
    top = {
        p.name for p in root.iterdir()
        if p.name not in {".git", "node_modules", ".next", "dist", "build", "__pycache__", ".venv"}
    }
    has_root_skill = "SKILL.md" in top
    has_claude_skill = any(".claude" in p.parts and "skills" in p.parts and p.name == "SKILL.md" for p in file_paths)
    has_agent_docs = any(p.name in {"CLAUDE.md", "AGENTS.md", "GEMINI.md"} for p in file_paths)
    has_modes = any(p.parts and "modes" in p.parts for p in file_paths)
    has_app_code = any(
        (rel.parts and rel.parts[0] in {"src", "app", "pages", "components", "public"})
        for rel in (p.relative_to(root) for p in file_paths)
    )
    has_deploy = any(p.name in {"vercel.json", "docker-compose.yml", "Dockerfile"} for p in file_paths) or path_exists(root, "supabase")
    has_portfolio_words = "portfolio" in root.name.lower() or "portfolio" in (root / "README.md").read_text(encoding="utf-8", errors="ignore").lower() if (root / "README.md").exists() else False

    if (has_root_skill or has_claude_skill) and has_app_code:
        return "AI application repo with embedded skills"
    if has_root_skill or has_claude_skill:
        if has_modes or has_agent_docs:
            return "standard skill + agent workflow repo"
        return "standard skill repo"
    if has_app_code and has_agent_docs:
        return "AI application repo"
    if has_modes or has_agent_docs:
        return "agent workflow repo"
    if has_portfolio_words:
        return "portfolio / showcase repo"
    if has_app_code or has_deploy:
        return "application repo"
    return "general repository"


def build_inventory(repo_path: Path):
    files = list(safe_walk_files(repo_path))
    top_level = [
        p for p in repo_path.iterdir()
        if p.name not in {".git", "node_modules", ".next", "dist", "build", "__pycache__", ".venv"}
    ]
    top_dirs = sorted([p.name for p in top_level if p.is_dir()])
    top_files = sorted([p.name for p in top_level if p.is_file()])
    frameworks, deployment, storage = collect_frameworks(repo_path, set(top_files))

    ai_signals = {
        "has_claude_md": any(p.name == "CLAUDE.md" for p in files),
        "has_agents_md": any(p.name == "AGENTS.md" for p in files),
        "has_gemini_md": any(p.name == "GEMINI.md" for p in files),
        "skill_md_count": sum(1 for p in files if p.name == "SKILL.md"),
        "has_modes_dir": any("modes" in p.parts for p in files),
        "has_mcp_config": any(p.name in {".mcp.json", ".mcp.json.example"} for p in files),
        "has_edge_functions": any("functions" in p.parts and "supabase" in p.parts for p in files),
    }

    inventory = {
        "repo_path": str(repo_path),
        "repo_name": repo_path.name,
        "top_level_dirs": top_dirs,
        "top_level_files": top_files,
        "scanned_entry_count": len(files),
        "languages": detect_languages(files),
        "frameworks": frameworks,
        "deployment_signals": deployment,
        "storage_signals": storage,
        "ai_signals": ai_signals,
        "classification": classify_repo(repo_path, files),
    }
    return inventory


def main():
    parser = argparse.ArgumentParser(description="Build a lightweight structural inventory for an AI/product repository.")
    parser.add_argument("repo_path", help="Path to the local repository")
    parser.add_argument("--json-out", help="Optional path to save JSON output")
    args = parser.parse_args()

    repo_path = Path(args.repo_path).expanduser().resolve()
    inventory = build_inventory(repo_path)
    payload = json.dumps(inventory, ensure_ascii=False, indent=2)
    print(payload)
    if args.json_out:
        Path(args.json_out).write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
