# 变更日志 · 奶家族像素表情包

## v1.0.0（2027-01-01）· 首个公开版本

- **Codex Skill 完整收录**：`SKILL.md`、角色定稿（`references/models.md`）、动作与节奏（`references/motion-quality.md`）、微信导出规格（`references/wechat-delivery.md`）与三枚 240×240 动态示例（奶猫踩奶、奶鼠递奶酪、奶猫玩毛线）。
- **自动检查**：`scripts/check_gif.py` 校验画布 / 透明底 / 循环 / 文件大小；`scripts/check_visual.py` 对 9 张代表帧做像素基线回归；`pytest` 12 项测试；Ruff 代码风格门禁接入 `.github/workflows/ci.yml`。
- **品牌化三语 README**：新增 `readme/banner.webp`、`demo.gif`、`family.webp` 与 `logo.png`；English / 简体中文 / 日本語 README 重点前置并统一 Naiwa Studio 视觉。
