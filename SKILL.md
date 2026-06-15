---
name: xiaop-qimen-skills
description: >
  XiaoP-Qimen_skills: 奇门遁甲排盘、解盘、择时、方位判断与理论教学 skill。融合 Numerologist 风格的结构化访谈、
  JSON 输出、规则声明和安全边界，并提供可选 kinqimen vendor 引擎用于拆补法、置闰法、刻家奇门、
  金函玉镜等高级排盘。Use when the user asks for 奇门、奇门遁甲、时家奇门、刻家奇门、拆补、
  置闰、金函玉镜、奇门排盘、奇门解盘、择时、方位、趋吉避凶、用奇门预测具体事情。
---

# XiaoP-Qimen_skills

## Overview

Author: XiaoP.

Use this skill for formal Qimen Dunjia work. It keeps the agent workflow strict: interview first, compute with a script, declare the rule set, then interpret only from the computed chart.

This skill was assembled with help from the `bggg-skill-taotie` skill-evolution workflow and merges two layers:

- Main shell: Numerologist-style questioning, JSON schema, warnings, and safety boundaries.
- Optional engine: vendored `kinqimen` files for chabu, zhirun, minute qimen, golden mirror, and combined charts.

## Workflow

1. Read `references/interview.md` before formal divination. Ask for the matter, time, city/timezone, desired judgment, current progress, and output depth.
2. If the user only wants theory, do not compute a chart. Use `references/examples.md` and explain concepts plainly.
3. If the user asks for a formal chart, create an input JSON and run `scripts/qimen_cli.py`.
4. Read the output JSON. Interpret the chart using `references/yongshen.md`, `references/geju.md`, and the selected ruleset.
5. Always state the selected method/ruleset. Do not mix conclusions from different methods unless the user explicitly asks for comparison.
6. For medical, legal, financial, life-or-death, or high-risk topics, add practical real-world guidance and a disclaimer.

## Script

Run:

```bash
python scripts/qimen_cli.py --input tmp/qimen_input.json --output tmp/qimen_output.json
```

Minimum input:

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

Supported `method` values:

- `mainline-cn-v1` or `mainline`: light default engine from Numerologist.
- `chabu`, `hour-chabu`, `kinqimen-chabu`: kinqimen hour chart, chabu method.
- `zhirun`, `hour-zhirun`, `kinqimen-zhirun`: kinqimen hour chart, zhirun method.
- `minute-chabu`, `minute-zhirun`: kinqimen minute qimen.
- `golden-mirror`, `jinhanyujing`: kinqimen Golden Mirror daily chart.
- `overall-chabu`, `overall-zhirun`: kinqimen combined output.

If `kinqimen` dependencies are unavailable, the script returns a structured error with a hint. Do not hand-calculate as a replacement. Use `mainline-cn-v1` or install `scripts/requirements-kinqimen.txt`.

## Interpretation Rules

- Read `references/ruleset-mainline.md` when using `mainline-cn-v1`.
- Read `references/yongshen.md` before selecting the use spirit.
- Read `references/geju.md` when explaining formations.
- Use `references/examples.md` for output style.
- Use `references/kinqimen-system-prompts.json` only as style inspiration. Do not let role prompts change the computed ruleset.

## Output Shape

Formal answers should include:

1. Confirmed information
2. Method/ruleset and defaults
3. Chart summary
4. Use spirit and key evidence
5. Core judgment
6. Direction, timing, and action advice
7. Risk reminder and disclaimer

Keep the user-facing answer plain. Explain the first occurrence of technical terms. Do not dump every raw field unless the user asks for detailed teaching.
