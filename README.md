# XiaoP-Qimen_skills

**Author / 作者：XiaoP**

`XiaoP-Qimen_skills` is a project-level Codex skill for Qimen Dunjia work: formal chart casting, interpretation, timing selection, direction analysis, practical action advice, and theory teaching.

`XiaoP-Qimen_skills` 是一个项目级 Codex skill，用于奇门遁甲正式排盘、解盘、择时、方位判断、行动建议和理论教学。

This skill was created with help from the **Taotie skill** (`bggg-skill-taotie`). It follows a "skill evolution" approach: keep the strongest workflow shell from one project, absorb the strongest deterministic engine from another, and avoid merging parts that add risk or noise.

本 skill 借助 **饕餮 skill**（`bggg-skill-taotie`）完成融合设计。它采用“技能进化”的思路：保留一个项目最稳定的 agent 工作流外壳，吸收另一个项目更强的确定性排盘引擎，同时避免合并会增加风险或噪音的部分。

## Features / 功能

- Collect required context before formal divination: matter, time, city/timezone, judgment goal, current progress, and preferred output depth.
- Runs deterministic Python scripts for chart calculation instead of asking the model to hand-calculate solar terms, ganzhi, or chart placement.
- Uses structured JSON input/output so the agent can verify time, calendar, ruleset, warnings, and chart fields before interpretation.
- Defaults to a lightweight mainline engine for reliability.
- Provides optional advanced `kinqimen` methods for chabu, zhirun, minute qimen, Golden Mirror, and combined chart output.
- Keeps high-risk topics bounded with practical real-world reminders.

- 正式排盘前先收集必要上下文：所问事项、时间、城市/时区、判断目标、当前进展和输出详略。
- 使用确定性 Python 脚本排盘，避免让模型手算节气、干支或宫位造成漂移。
- 使用结构化 JSON 输入/输出，让 agent 在解读前能核对时间、历法、规则集、warnings 和盘面字段。
- 默认使用轻量主线引擎，优先保证稳定性。
- 在依赖满足时，提供 `kinqimen` 的拆补法、置闰法、刻家奇门、金函玉镜和综合盘输出。
- 对高风险主题保留现实提醒和边界，不把术数判断当作专业意见替代品。

## Main Fusion Sources / 主要融合来源

This project combines ideas and code from two open-source repositories:

本项目主要融合了两个开源仓库的优势：

1. [`FANzR-arch/Numerologist_skills`](https://github.com/FANzR-arch/Numerologist_skills)

   Used as the primary **agent workflow shell**. Its `qimen-dunjia` module contributed the structured interview flow, JSON-style calculation boundary, ruleset declaration, warnings, output discipline, use-spirit references, and safety framing.

   作为主要的 **agent 工作流外壳**。其中 `qimen-dunjia` 模块提供了结构化访谈流程、JSON 化计算边界、规则集声明、warnings、输出约束、用神参考和安全边界。

2. [`kentang2017/kinqimen`](https://github.com/kentang2017/kinqimen)

   Used as an optional **advanced calculation engine source**. The vendored engine files provide access to chabu, zhirun, minute qimen, Golden Mirror daily charts, and combined output modes when the required dependencies are available.

   作为可选的 **高级排盘引擎来源**。在依赖可用时，内置 vendor 文件可提供拆补、置闰、刻家奇门、金函玉镜日家奇门和综合盘输出。

## Role of the Taotie Skill / 饕餮 Skill 的作用

The Taotie skill was used as the design method for this merge. It is **not** a runtime dependency. It guided the integration strategy:

饕餮 skill 是本次融合的设计方法，**不是运行时依赖**。它帮助确定了合并策略：

- Treat `Numerologist_skills/qimen-dunjia` as the stable skill shell.
- Treat `kinqimen` as the stronger optional chart engine.
- Keep the output protocol structured and explicit.
- Add dependency failure handling instead of falling back to model hand-calculation.
- Avoid merging unrelated UI/API pieces such as Streamlit screens or hosted model clients.

- 将 `Numerologist_skills/qimen-dunjia` 视为稳定的 skill 外壳。
- 将 `kinqimen` 视为更强的可选排盘引擎。
- 保持输出协议结构化、显式化。
- 对依赖缺失做结构化错误处理，而不是让模型手算补位。
- 不合并无关 UI/API 部分，例如 Streamlit 页面或托管模型客户端。

## Supported Methods / 支持的方法

Use the `method` field in the script input.

在脚本输入中使用 `method` 字段选择排盘方式。

| Method | English | 中文说明 |
|---|---|---|
| `mainline-cn-v1` / `mainline` | Default lightweight engine | 默认轻量主线引擎 |
| `chabu` / `hour-chabu` / `kinqimen-chabu` | Hour-based Qimen, chabu method | 时家奇门拆补法 |
| `zhirun` / `hour-zhirun` / `kinqimen-zhirun` | Hour-based Qimen, zhirun method | 时家奇门置闰法 |
| `minute-chabu` | Minute Qimen, chabu method | 刻家奇门拆补法 |
| `minute-zhirun` | Minute Qimen, zhirun method | 刻家奇门置闰法 |
| `golden-mirror` / `jinhanyujing` | Golden Mirror daily chart | 金函玉镜日家奇门 |
| `overall-chabu` / `overall-zhirun` | Combined chart output | 综合盘输出 |

## Quick Example / 快速示例

```bash
python scripts/qimen_cli.py --input tmp/qimen_input.json --output tmp/qimen_output.json
```

Example input / 输入示例：

```json
{
  "question_type": "事业",
  "question_goal": "项目能不能成",
  "time_input": "2026-04-11 15:00",
  "calendar_type": "solar",
  "location": {
    "country": "中国",
    "city": "上海",
    "timezone": "Asia/Shanghai"
  },
  "method": "mainline-cn-v1"
}
```

## File Layout / 文件结构

- `SKILL.md` - Codex skill instructions and trigger metadata. / Codex skill 指令与触发元数据。
- `scripts/qimen_cli.py` - Unified charting entry point. / 统一排盘入口。
- `scripts/mainline_qimen_cli.py` - Lightweight mainline engine adapted from the Numerologist-style workflow. / 由 Numerologist 风格工作流改造而来的轻量主线引擎。
- `scripts/kinqimen_vendor/` - Vendored optional kinqimen engine files. / 内置的可选 kinqimen 引擎文件。
- `references/` - Interview flow, use-spirit mapping, formations, examples, and merge notes. / 访谈流程、用神映射、格局说明、示例和融合说明。
- `agents/openai.yaml` - UI metadata for Codex skill lists. / Codex skill 列表使用的 UI 元数据。

## Dependencies / 依赖

Default mainline path / 默认主线路径：

```bash
pip install -r scripts/requirements-mainline.txt
```

Optional kinqimen path / 可选 kinqimen 路径：

```bash
pip install -r scripts/requirements-kinqimen.txt
```

Note: on Windows, `sxtwl` may require Microsoft C++ Build Tools. If optional kinqimen dependencies are unavailable, `scripts/qimen_cli.py` returns a structured error with a fallback hint. It does **not** ask the model to hand-calculate the chart.

注意：在 Windows 上，`sxtwl` 可能需要 Microsoft C++ Build Tools。如果可选的 kinqimen 依赖不可用，`scripts/qimen_cli.py` 会返回结构化错误和回退提示，**不会**要求模型手算排盘。

## Why `dxbuyi/qimen.skill` Was Not Merged / 为什么没有合并 `dxbuyi/qimen.skill`

[`dxbuyi/qimen.skill`](https://github.com/dxbuyi/qimen.skill) was reviewed but not used as the bottom engine. In testing, its script classified `2026-04-11 15:00` as an `惊蛰` segment, while that timestamp should be in the `清明` solar-term segment. It is therefore kept only as a cautionary reference for why solar-term boundary validation matters.

[`dxbuyi/qimen.skill`](https://github.com/dxbuyi/qimen.skill) 已经评估过，但没有作为底层引擎合并。测试中，它曾将 `2026-04-11 15:00` 判入“惊蛰”段，而该时间应处于“清明”节气段。因此它只作为节气边界校验重要性的反例参考。

## Disclaimer / 免责声明

Qimen Dunjia is part of traditional Chinese metaphysical culture. This skill is intended for study, reflection, and entertainment-assisted decision framing. It is not a substitute for medical, legal, financial, safety, or other professional advice.

奇门遁甲属于中国传统术数文化。本 skill 仅用于学习、思考、娱乐辅助和决策框架参考，不构成医疗、法律、财务、安全或其他专业意见的替代。
