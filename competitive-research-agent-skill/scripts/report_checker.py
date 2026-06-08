#!/usr/bin/env python3
"""Check whether a competitive research report contains required sections."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "调研背景",
    "调研目的",
    "竞品选择",
    "产品背景",
    "功能流程",
    "功能结构",
    "设计细节",
    "优劣势",
    "转化方案",
    "结论",
]


SECTION_ALIASES = {
    "功能流程": ["功能流程", "使用流程", "流程分析"],
    "优劣势": ["优劣势", "优势", "不足", "优劣势分析"],
    "转化方案": ["转化方案", "方案转化", "落地方案", "迁移建议"],
}


SUGGESTIONS = {
    "调研背景": "补充当前业务背景、核心问题、目标用户和为什么需要调研。",
    "调研目的": "明确本次调研属于市场监控还是学习借鉴，并说明调研边界。",
    "竞品选择": "说明候选竞品、选择维度、竞品类型以及最终纳入原因。",
    "产品背景": "补充竞品定位、目标用户、商业模式、特色、优势和不足。",
    "功能流程": "从用户视角描述进入功能、关键操作、页面跳转和任务完成路径。",
    "功能结构": "围绕目标模块拆解一级模块、子模块和可交互子功能。",
    "设计细节": "逐项分析子功能解决的问题、设计方式、设计原因、优缺点和业务适配性。",
    "优劣势": "总结竞品方案的优势、不足，以及这些优缺点对当前业务的影响。",
    "转化方案": "把可借鉴点转化为当前业务可落地的功能、流程或规则建议。",
    "结论": "收束核心发现、方案建议和后续需要验证的问题。",
}


def normalize_text(text: str) -> str:
    """Normalize markdown text before section matching."""
    text = text.replace("\ufeff", "")
    text = re.sub(r"[ \t]+", " ", text)
    return text


def section_patterns(section_name: str) -> list[str]:
    """Build heading-aware and loose matching patterns for a section."""
    aliases = SECTION_ALIASES.get(section_name, [section_name])
    patterns: list[str] = []
    for alias in aliases:
        escaped = re.escape(alias)
        patterns.append(rf"^#+\s*(?:\d+(?:\.\d+)*[\.、]?\s*)?{escaped}\b")
        patterns.append(rf"(?:^|\n)\s*(?:\d+(?:\.\d+)*[\.、]?\s*)?{escaped}\s*[:：]")
    return patterns


def find_sections(markdown: str) -> tuple[list[str], list[str]]:
    """Return covered and missing required sections."""
    covered: list[str] = []
    missing: list[str] = []

    for section in REQUIRED_SECTIONS:
        found = any(
            re.search(pattern, markdown, flags=re.IGNORECASE | re.MULTILINE)
            for pattern in section_patterns(section)
        )
        if found:
            covered.append(section)
        else:
            missing.append(section)

    return covered, missing


def score_report(covered_count: int) -> int:
    """Calculate completeness score as an integer percentage."""
    return round(covered_count / len(REQUIRED_SECTIONS) * 100)


def build_feedback(covered: list[str], missing: list[str]) -> str:
    """Format checker results for console output."""
    score = score_report(len(covered))
    lines = [
        "竞品调研报告完整度检查",
        "=" * 28,
        f"完整度评分：{score}/100",
        f"已覆盖模块：{len(covered)}/{len(REQUIRED_SECTIONS)}",
        "",
        "已覆盖：",
    ]

    lines.extend(f"- {section}" for section in covered) if covered else lines.append("- 无")

    lines.extend(["", "缺失模块："])
    lines.extend(f"- {section}" for section in missing) if missing else lines.append("- 无")

    lines.extend(["", "修改建议："])
    if missing:
        for section in missing:
            lines.append(f"- {section}：{SUGGESTIONS[section]}")
    else:
        lines.append("- 报告关键模块已完整。建议继续检查结论是否与原始业务问题强相关。")

    if score < 70:
        lines.extend(
            [
                "",
                "总体建议：当前报告结构缺口较多，建议先补齐缺失模块，再优化分析深度。",
            ]
        )
    elif score < 100:
        lines.extend(
            [
                "",
                "总体建议：报告已有基础结构，建议补齐缺失模块并检查功能拆解颗粒度。",
            ]
        )
    else:
        lines.extend(
            [
                "",
                "总体建议：结构完整，可以进一步检查证据来源、业务适配性和方案可执行性。",
            ]
        )

    return "\n".join(lines)


def read_markdown(path: Path) -> str:
    """Read a markdown file with basic error handling."""
    if not path.exists():
        raise FileNotFoundError(f"文件不存在：{path}")
    if not path.is_file():
        raise ValueError(f"路径不是文件：{path}")
    if path.suffix.lower() not in {".md", ".markdown"}:
        raise ValueError("请输入 Markdown 文件，扩展名应为 .md 或 .markdown")
    return path.read_text(encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="检查竞品调研报告是否包含必要模块，并输出完整度评分。"
    )
    parser.add_argument("markdown_file", help="待检查的 Markdown 报告路径")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    report_path = Path(args.markdown_file)

    try:
        markdown = normalize_text(read_markdown(report_path))
        covered, missing = find_sections(markdown)
        print(build_feedback(covered, missing))
        return 0 if not missing else 1
    except (OSError, ValueError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

