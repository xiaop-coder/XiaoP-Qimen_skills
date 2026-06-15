# XiaoP-Qimen_skills Taotie Merge Notes

Author: XiaoP

## What Was Merged

This skill uses `Numerologist_skills/qimen-dunjia` as the agent shell and `kentang2017/kinqimen` as an optional vendor engine. The integration plan was created with help from `bggg-skill-taotie`.

Keep:

- Structured interview before formal charting
- JSON input and output
- Explicit method/ruleset declaration
- Warnings and dependency errors
- Safety boundaries for high-risk topics

Add from kinqimen:

- Chabu hour chart
- Zhirun hour chart
- Minute qimen
- Golden Mirror daily chart
- Combined output
- Optional role style references

## What Was Not Merged

- Streamlit UI
- Cerebras API client
- README and promotional assets
- dxbuyi/qimen.skill engine

`dxbuyi/qimen.skill` is retained only as a cautionary comparison: in manual testing it classified `2026-04-11 15:00` as 惊蛰, while the date should be in the 清明 solar-term segment.

## Dependency Notes

The default `mainline-cn-v1` path uses `lunar_python` and is lightweight.

The optional kinqimen paths require `sxtwl`, `ephem`, and `bidict`. On Windows, `sxtwl` may require Microsoft C++ Build Tools. If unavailable, `scripts/qimen_cli.py` returns a structured error instead of falling back to hand calculation.
