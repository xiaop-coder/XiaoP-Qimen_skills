# XiaoP-Qimen_skills

Author: **XiaoP**

`XiaoP-Qimen_skills` is a project-level Codex skill for Qimen Dunjia work: formal chart casting, interpretation, timing selection, direction analysis, practical action advice, and theory teaching.

This skill was created with help from the **饕餮 skill** (`bggg-skill-taotie`), using its "skill evolution" approach: keep the strongest parts of one project as the agent shell, absorb the strongest parts of another project as the deterministic calculation engine, and avoid merging parts that increase risk or noise.

## What This Skill Does

- Collects the required context before formal divination: matter, time, city/timezone, judgment goal, current progress, and preferred output depth.
- Runs deterministic Python scripts for chart calculation instead of asking the model to hand-calculate solar terms, ganzhi, or chart placement.
- Uses a structured JSON input/output workflow so the agent can verify time, calendar, ruleset, warnings, and chart fields before interpreting.
- Defaults to a lightweight mainline engine for reliability.
- Provides optional advanced `kinqimen` methods for users who explicitly want chabu, zhirun, minute qimen, Golden Mirror, or combined chart output.
- Keeps high-risk topics bounded with practical real-world reminders.

## Main Fusion Sources

This project combines ideas and code from two open-source repositories:

1. [`FANzR-arch/Numerologist_skills`](https://github.com/FANzR-arch/Numerologist_skills)

   Used as the primary **agent workflow shell**. The `qimen-dunjia` module contributed the structured interview flow, JSON-style calculation boundary, ruleset declaration, warnings, output discipline, use-spirit references, and safety framing.

2. [`kentang2017/kinqimen`](https://github.com/kentang2017/kinqimen)

   Used as an optional **advanced calculation engine source**. The vendored engine files provide access to chabu, zhirun, minute qimen, Golden Mirror daily charts, and combined output modes when the required dependencies are available.

## Role of the Taotie Skill

The 饕餮 skill was used as the design method for this merge. Its contribution was not a runtime dependency; it guided the integration strategy:

- Treat `Numerologist_skills/qimen-dunjia` as the stable skill shell.
- Treat `kinqimen` as the stronger optional chart engine.
- Keep the output protocol structured and explicit.
- Add dependency failure handling instead of falling back to model hand-calculation.
- Avoid merging unrelated UI/API pieces such as Streamlit screens or hosted model clients.

## Supported Methods

Use the `method` field in the script input:

| Method | Purpose |
|---|---|
| `mainline-cn-v1` / `mainline` | Default lightweight engine |
| `chabu` / `hour-chabu` / `kinqimen-chabu` | Hour-based Qimen, chabu method |
| `zhirun` / `hour-zhirun` / `kinqimen-zhirun` | Hour-based Qimen, zhirun method |
| `minute-chabu` | Minute Qimen, chabu method |
| `minute-zhirun` | Minute Qimen, zhirun method |
| `golden-mirror` / `jinhanyujing` | Golden Mirror daily chart |
| `overall-chabu` / `overall-zhirun` | Combined chart output |

## Quick Example

```bash
python scripts/qimen_cli.py --input tmp/qimen_input.json --output tmp/qimen_output.json
```

Example input:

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

## File Layout

- `SKILL.md` - Codex skill instructions and trigger metadata.
- `scripts/qimen_cli.py` - Unified charting entry point.
- `scripts/mainline_qimen_cli.py` - Lightweight mainline engine adapted from the Numerologist-style workflow.
- `scripts/kinqimen_vendor/` - Vendored optional kinqimen engine files.
- `references/` - Interview flow, use-spirit mapping, formations, examples, and merge notes.
- `agents/openai.yaml` - UI metadata for Codex skill lists.

## Dependencies

Default mainline path:

```bash
pip install -r scripts/requirements-mainline.txt
```

Optional kinqimen path:

```bash
pip install -r scripts/requirements-kinqimen.txt
```

Note: on Windows, `sxtwl` may require Microsoft C++ Build Tools. If optional kinqimen dependencies are unavailable, `scripts/qimen_cli.py` returns a structured error with a fallback hint. It does **not** ask the model to hand-calculate the chart.

## Why `dxbuyi/qimen.skill` Was Not Merged

[`dxbuyi/qimen.skill`](https://github.com/dxbuyi/qimen.skill) was reviewed but not used as the bottom engine. In testing, its script classified `2026-04-11 15:00` as an `惊蛰` segment, while that timestamp should be in the `清明` solar-term segment. It is therefore kept only as a cautionary reference for why solar-term boundary validation matters.

## Disclaimer

Qimen Dunjia is part of traditional Chinese metaphysical culture. This skill is intended for study, reflection, and entertainment-assisted decision framing. It is not a substitute for medical, legal, financial, safety, or other professional advice.
