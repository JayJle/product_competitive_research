#!/usr/bin/env python3
"""Generate a markdown competitor comparison matrix for 2-4 competitors."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


DIMENSIONS = [
    "产品定位",
    "目标用户",
    "核心需求",
    "解决方案",
    "核心功能",
    "优势",
    "不足",
    "可借鉴点",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="根据 2-4 个竞品名称生成竞品对比矩阵 Markdown 文件。"
    )
    parser.add_argument("competitors", nargs="*", help="竞品名称，支持 2-4 个")
    parser.add_argument(
        "-o",
        "--output",
        default="competitor_matrix.md",
        help="输出文件路径，默认 competitor_matrix.md",
    )
    return parser.parse_args()


def prompt_competitors() -> list[str]:
    """Collect competitor names interactively when CLI args are missing."""
    print("请输入 2-4 个竞品名称。输入空行结束。")
    competitors: list[str] = []
    while len(competitors) < 4:
        value = input(f"竞品 {len(competitors) + 1}: ").strip()
        if not value:
            break
        competitors.append(value)
    return competitors


def validate_competitors(competitors: list[str]) -> list[str]:
    """Validate competitor count and remove accidental duplicates."""
    cleaned: list[str] = []
    seen: set[str] = set()

    for name in competitors:
        normalized = name.strip()
        if not normalized:
            continue
        key = normalized.casefold()
        if key not in seen:
            cleaned.append(normalized)
            seen.add(key)

    if not 2 <= len(cleaned) <= 4:
        raise ValueError("请提供 2-4 个不重复的竞品名称。")
    return cleaned


def build_matrix(competitors: list[str]) -> str:
    """Build markdown content for the comparison matrix."""
    header = ["对比维度", *competitors]
    separator = ["---"] * len(header)
    rows = []

    for dimension in DIMENSIONS:
        rows.append([dimension, *["待补充" for _ in competitors]])

    lines = [
        "# 竞品对比矩阵",
        "",
        "## 使用说明",
        "",
        "- 请围绕同一个调研目标填写，不要把不同模块的结论混在同一张表中。",
        "- 每个单元格尽量写具体观察，例如字段、流程、交互、规则或业务限制。",
        "- 填写完成后，继续总结哪些设计可直接借鉴、哪些需要调整、哪些不适合当前业务。",
        "",
        "| " + " | ".join(header) + " |",
        "| " + " | ".join(separator) + " |",
    ]

    for row in rows:
        lines.append("| " + " | ".join(row) + " |")

    lines.extend(
        [
            "",
            "## 初步结论",
            "",
            "### 可借鉴点",
            "",
            "- ",
            "",
            "### 需要调整的设计",
            "",
            "- ",
            "",
            "### 不建议采纳的设计",
            "",
            "- ",
        ]
    )

    return "\n".join(lines) + "\n"


def write_output(path: Path, content: str) -> None:
    """Write markdown content to disk."""
    path.write_text(content, encoding="utf-8")


def main() -> int:
    args = parse_args()

    try:
        competitors = args.competitors or prompt_competitors()
        competitors = validate_competitors(competitors)
        content = build_matrix(competitors)
        output_path = Path(args.output)
        write_output(output_path, content)
        print(f"已生成竞品对比矩阵：{output_path}")
        return 0
    except ValueError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"写入文件失败：{exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())

