# Competitive Research Agent Skill

## 项目背景

竞品调研经常被误解为“找几个竞品截图，然后照着做”。真实有效的竞品调研应该聚焦在具体功能或需求解决方案上，通过分析竞品的产品定位、业务场景、用户流程、功能结构和设计细节，反推出竞品背后的解决思路，并结合自身业务目标转化为可落地的产品方案。

本项目将“竞品调研方法论”标准化为一个可复用的 Agent Skill，用于指导 AI Agent 在不同业务场景中稳定完成竞品选择、功能拆解、设计分析、方案总结和质量自检。项目同时包含模板、脚本、测试用例和迭代记录，适合作为 Agent Skill 设计与优化能力的作品集项目。

## 什么是 Agent Skill

Agent Skill 是一组可复用的领域指令、工作流程、工具说明、输出模板和质量检查规则。它的作用是让通用 Agent 在特定任务中具备更稳定的执行方式，减少每次从零解释任务背景的成本。

一个设计良好的 Agent Skill 通常包含：

- 明确的触发场景和输入要求
- 领域方法论和判断规则
- 标准化执行流程
- 可复用输出模板
- 质量检查和失败兜底机制
- 可执行脚本或辅助工具
- 基于测试和反馈的迭代记录

## 本项目解决什么问题

本项目解决竞品调研中常见的四类问题：

1. 调研目标不清晰：Agent 容易泛泛分析市场，而不是围绕具体问题拆解方案。
2. 竞品选择不准确：直接竞品、间接竞品、参考产品混用，导致结论无法落地。
3. 分析颗粒度不稳定：只停留在功能列表，没有拆解流程、子模块、交互细节和设计原因。
4. 输出质量难验证：报告缺少关键模块时不容易被发现，难以形成持续迭代闭环。

## Skill 的核心能力

- 识别调研目的：区分市场监控与学习借鉴两类任务。
- 选择合适竞品：基于用户、需求、解决方案三个维度判断竞品类型。
- 支持 B 端调研：针对 B 端信息难获取、业务差异大的特点提供搜索和兜底策略。
- 拆解功能方案：围绕目标模块分析产品背景、使用流程、功能结构和设计细节。
- 输出转化结论：将竞品做法转化为适合自身业务的产品方案建议。
- 辅助质量检查：使用 Python 脚本检查报告模块完整性。
- 支持持续迭代：通过测试用例和 iteration log 记录 Agent 输出问题、失败原因和优化结果。

## 项目文件结构

```text
.
├── README.md
├── SKILL.md
├── methodology.md
├── templates/
│   ├── competitive_research_report_template.md
│   ├── competitor_selection_matrix.md
│   └── feature_analysis_template.md
├── scripts/
│   ├── report_checker.py
│   └── competitor_matrix_generator.py
├── test_cases/
│   ├── test_case_01_restaurant_search.md
│   ├── test_case_02_scrm_customer_management.md
│   └── test_case_03_user_growth_system.md
└── iteration_log.md
```

## 如何使用

1. 阅读 `SKILL.md`，了解可被 Agent Skill 系统识别的正式入口、触发描述和执行指令；阅读 `methodology.md`，了解更完整的方法论设计说明。
2. 根据调研场景选择合适模板：
   - 完整报告使用 `templates/competitive_research_report_template.md`
   - 竞品筛选使用 `templates/competitor_selection_matrix.md`
   - 功能模块拆解使用 `templates/feature_analysis_template.md`
3. 使用 `test_cases/` 中的测试用例评估 Agent 是否能稳定执行该 Skill。
4. 使用 `scripts/report_checker.py` 检查最终报告是否包含关键模块。
5. 将每次测试发现的问题记录到 `iteration_log.md`，形成“测试 - 失败分析 - 优化 - 再测试”的迭代闭环。

## 如何运行脚本

### 检查竞品调研报告完整度

```bash
python scripts/report_checker.py path/to/report.md
```

脚本会输出：

- 完整度评分
- 已覆盖模块
- 缺失模块
- 修改建议

### 生成竞品对比矩阵

```bash
python scripts/competitor_matrix_generator.py 大众点评 "Google Maps" 小红书
```

脚本会在当前目录生成 `competitor_matrix.md`，包含产品定位、目标用户、核心需求、解决方案、核心功能、优势、不足和可借鉴点等维度。

也可以交互式运行：

```bash
python scripts/competitor_matrix_generator.py
```

## 如何用于作品集 / 简历

本项目可用于展示以下能力：

- Agent Skill 设计能力：将个人方法论抽象为可复用的 Agent 执行规范。
- 产品方法论沉淀能力：把竞品调研从经验型工作转化为标准化流程。
- 输出质量控制能力：通过模板和脚本降低 Agent 输出遗漏关键模块的风险。
- 评估与迭代能力：通过测试用例和 iteration log 展示基于反馈优化 Skill 的过程。
- 工具化意识：使用 Python 脚本辅助报告检查和矩阵生成，提高重复任务效率。

简历描述示例：

> 设计并实现 Competitive Research Agent Skill，将竞品调研方法论标准化为 Agent 可执行流程，包含领域指令、竞品选择规则、报告模板、质量检查脚本、测试用例和迭代记录，用于提升 AI Agent 在产品调研场景中的输出稳定性和可复用性。
