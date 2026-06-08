---
name: competitive-research-agent
description: Standardized competitive research workflow for product managers and AI agents. Use when conducting competitor analysis, feature teardown, product benchmarking, B2B/SaaS research, market monitoring, customer management research, user growth system analysis, search/recommendation experience research, or turning competitor insights into actionable product recommendations.
---

# Competitive Research Agent

## Purpose

Use this skill to conduct structured competitive research around a specific business problem or product module. The goal is not to copy competitors, but to identify how competitors understand the problem, organize workflows, structure features, design interaction details, and convert those insights into product decisions for the user's own context.

For the full portfolio methodology and background, read `methodology.md`. For reusable report formats, use the files in `templates/`.

## Required Inputs

Before starting, extract or infer these fields:

- Research background: current product, business context, and why research is needed.
- Core problem: the specific user, business, or product problem to solve.
- Research purpose: market monitoring or learning/reference.
- Target users: users, roles, buyers, operators, or administrators involved.
- Target module: the feature area to analyze.
- Known competitors: products named by the user, if any.
- Output format: report, selection matrix, feature teardown, or recommendation summary.

If inputs are missing, proceed with reasonable assumptions and label them clearly.

## When To Use Which Resources

- Use `templates/competitive_research_report_template.md` for a complete report.
- Use `templates/competitor_selection_matrix.md` when the user needs help choosing competitors.
- Use `templates/feature_analysis_template.md` when the user asks for a module or feature teardown.
- Run `scripts/report_checker.py <report.md>` before final delivery when a Markdown report exists.
- Run `scripts/competitor_matrix_generator.py <competitor_a> <competitor_b> [competitor_c] [competitor_d]` to create a comparison matrix skeleton.
- Use `test_cases/` to evaluate whether updates to the skill still work on realistic tasks.
- Record failures and improvements in `iteration_log.md`.

## Core Rules

1. Focus on a concrete feature, module, or demand-side solution. Avoid generic industry summaries.
2. Tie every analysis point back to the user's original business problem.
3. Distinguish facts from inference. If information comes from public material only, say so.
4. For B2B or SaaS products, pay special attention to workflow, roles, permissions, data handoff, commercial model, and operational constraints.
5. Analyze design decisions at the level of flows, states, fields, filters, permissions, records, notifications, batch actions, and other interactive subfeatures.
6. End with product recommendations that explain what to keep, adjust, reject, or validate.

## Competitor Selection

Classify candidate products using three dimensions:

- User match: whether the target users or roles are the same.
- Need match: whether the core task or problem is the same or similar.
- Solution match: whether the feature form, workflow, or mechanism is the same or similar.

Use these categories:

- Direct competitor: same users, same needs, same solution.
- Indirect competitor: same users, similar needs, solution may differ.
- Reference product: different users, similar needs, same or relevant solution pattern.

Choose 2-4 competitors:

- Market monitoring: direct competitors plus indirect competitors.
- Learning/reference: direct competitors plus reference products.

For B2B research, use search patterns such as `industry + system category + solution keyword`, and prioritize mature SaaS products, help centers, demos, public product pages, case studies, and trialable products.

## Workflow

1. Clarify the research purpose.
   - Market monitoring: identify industry movement, competitor changes, business intent, and decision implications.
   - Learning/reference: analyze how competitors solve a problem and convert useful ideas into the user's own solution.

2. Select competitors.
   - List candidates.
   - Score user, need, and solution match.
   - Classify each as direct, indirect, or reference.
   - Select 2-4 and explain why.

3. Analyze the target module.
   - Product background: positioning, target users, market, business model, strengths, weaknesses.
   - User flow: entry point, steps, role handoff, state changes, completion path, failure path.
   - Feature structure: decompose from major modules into all interactive subfeatures.
   - Design details: for each subfeature, explain the problem solved, design approach, likely rationale, pros, cons, fit with the user's business, and migration recommendation.

4. Summarize and translate.
   - Explain how each competitor solves the concrete problem.
   - Compare strengths and weaknesses.
   - Convert insights into the user's product plan.
   - Identify what still needs user research, business confirmation, data validation, or prototype testing.

## Output Contract

For a full report, produce this structure:

```markdown
# Competitive Research Report: [Topic]

## 1. Research Background
## 2. Research Purpose
## 3. Competitor Selection
## 4. Product Background
## 5. Feature Flow
## 6. Feature Structure
## 7. Design Details
## 8. Strengths and Weaknesses
## 9. Translation Into Product Plan
## 10. Conclusion
```

Use this summary pattern when writing conclusions:

> To solve [problem/need], [competitor] provides/builds [major module] in [page/scenario]. This module contains [submodules]. Users complete [task] through [flow]. The feature helps users [how it solves the problem], which addresses or reduces [original business problem].

## Quality Check

Before finalizing, verify that the output:

- States research background, core problem, and target module.
- Identifies market monitoring or learning/reference as the research purpose.
- Explains competitor selection instead of only listing names.
- Uses 2-4 competitors unless the user explicitly asks otherwise.
- Labels direct competitors, indirect competitors, and reference products.
- Focuses on the target module instead of the entire product.
- Includes product background, user flow, feature structure, and design details.
- Breaks feature structure down to interactive subfeatures.
- Explains each key design detail with problem, design, rationale, pros/cons, fit, and migration recommendation.
- Produces actionable translation for the user's own product.
- Marks assumptions, public-source limitations, and unverified claims.

When a Markdown report exists, run:

```bash
python scripts/report_checker.py path/to/report.md
```

## Failure Handling

- If the research purpose is missing, default to learning/reference and state the assumption.
- If competitors are missing, propose candidates based on industry, system category, and solution keywords.
- If B2B product details are unavailable, use public materials and general workflow reasoning, then mark uncertainty.
- If the user provides too many competitors, narrow to the 2-4 most relevant and explain exclusions.
- If evidence is weak, avoid overclaiming and recommend follow-up validation.

