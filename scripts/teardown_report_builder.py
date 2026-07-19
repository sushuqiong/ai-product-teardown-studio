#!/usr/bin/env python
import argparse
import json
from pathlib import Path
import sys
import importlib.util


def load_module(module_path: Path, module_name: str):
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build_report(repo_path: Path):
    script_dir = Path(__file__).resolve().parent
    inventory_mod = load_module(script_dir / "repo_inventory.py", "repo_inventory_mod")
    feature_mod = load_module(script_dir / "feature_signal_scan.py", "feature_signal_scan_mod")

    inventory = inventory_mod.build_inventory(repo_path)
    files = feature_mod.scan_files(repo_path)
    signals = feature_mod.collect_signal_matches(files)
    pattern_hints = feature_mod.summarize_patterns(signals)

    product_modules = []
    top_dirs = set(inventory.get("top_level_dirs", []))
    if "src" in top_dirs or "app" in top_dirs:
        product_modules.append("前端或主应用层")
    if "components" in top_dirs:
        product_modules.append("组件层")
    if "supabase" in top_dirs:
        product_modules.append("后端/数据库与边缘函数层")
    if "docs" in top_dirs:
        product_modules.append("文档与协作层")
    if "modes" in top_dirs:
        product_modules.append("workflow / modes 层")

    ai_surface_lines = []
    if signals["agent_docs"]["present"]:
        ai_surface_lines.append("开发层：存在仓库级 agent 指南文档。")
    if signals["skills"]["present"]:
        ai_surface_lines.append("能力层：存在可复用 skill 结构或 `SKILL.md`。")
    if signals["modes"]["present"]:
        ai_surface_lines.append("路由层：存在 modes / 子模式文档。")
    if signals["edge_functions"]["present"] or signals["supabase"]["present"]:
        ai_surface_lines.append("运行时层：存在后端或 edge function 作为 AI/业务处理入口。")
    if signals["approval"]["present"]:
        ai_surface_lines.append("控制层：存在人审批准或置信度机制。")
    if not ai_surface_lines:
        ai_surface_lines.append("当前未发现强 agent surface，需更多上下文确认。")

    pattern_cards = []
    for hint in pattern_hints:
        pattern_cards.append(
            f"### {hint}\n"
            f"- 来源样本：`{repo_path.name}`\n"
            f"- 解决的问题：从仓库结构和信号中抽象出的复用模式\n"
            f"- 最小组成部件：请结合 README / CLAUDE / 配置文件继续人工确认\n"
            f"- 不能直接复制的部分：原文案、prompt、具体路由表达与品牌包装"
        )

    if not pattern_cards:
        pattern_cards.append(
            f"### 基础产品结构模式\n"
            f"- 来源样本：`{repo_path.name}`\n"
            f"- 解决的问题：仓库具备基础产品或工作流结构，但未出现强重复模式信号\n"
            f"- 最小组成部件：入口、模块、状态、数据、部署\n"
            f"- 不能直接复制的部分：项目命名、说明文案、专有提示词"
        )

    report = (
        f"# {repo_path.name} 产品拆解报告\n\n"
        f"## 1. 产品拆解摘要\n"
        f"- 主分类：{inventory['classification']}\n"
        f"- 主要语言：{', '.join(inventory['languages']) if inventory['languages'] else '未知'}\n"
        f"- 关键框架：{', '.join(inventory['frameworks']) if inventory['frameworks'] else '未检测到强框架信号'}\n"
        f"- 部署/基础设施：{', '.join(inventory['deployment_signals'] + inventory['storage_signals']) if (inventory['deployment_signals'] or inventory['storage_signals']) else '未检测到'}\n"
        f"- 产品骨架候选：{', '.join(product_modules) if product_modules else '需人工继续补全'}\n\n"
        f"## 2. AI 介入点地图\n"
        + "\n".join(f"- {line}" for line in ai_surface_lines)
        + "\n\n## 3. 可复用模式卡片\n"
        + "\n\n".join(pattern_cards)
        + f"\n\n## 4. 原创 skill 草案\n"
        f"- skill 名称：`ai-product-teardown-studio`\n"
        f"- 借鉴方式：只提炼 `{repo_path.name}` 的结构与模式，不复制其文案、提示词或路由表达\n"
        f"- 推荐吸收点：{', '.join(pattern_hints) if pattern_hints else '基础产品结构拆解方法'}\n"
        f"- 新定位：AI 产品/agent workflow 拆解与原创复用工作台\n"
    )
    return report, {"inventory": inventory, "signals": signals, "pattern_hints": pattern_hints}


def main():
    parser = argparse.ArgumentParser(description="Render a structured teardown markdown report for a repository.")
    parser.add_argument("repo_path", help="Path to the local repository")
    parser.add_argument("--md-out", help="Optional path to save markdown output")
    parser.add_argument("--json-out", help="Optional path to save companion JSON output")
    args = parser.parse_args()

    repo_path = Path(args.repo_path).expanduser().resolve()
    report, payload_obj = build_report(repo_path)
    print(report)
    if args.md_out:
        Path(args.md_out).write_text(report, encoding="utf-8")
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(payload_obj, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
