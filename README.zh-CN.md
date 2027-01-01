<p align="center">
  <img src="readme/banner.webp" alt="奶家族像素表情包 · Naiwa Pixel Stickers" width="100%">
</p>

<p align="center">
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/版本-v1.0.0-2f6b5b?style=for-the-badge" alt="版本 v1.0.0"></a>
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/actions"><img src="https://img.shields.io/badge/CI-Pillow%20%2B%20pytest%20%2B%20Ruff-8fe28a?style=for-the-badge&logo=github&logoColor=111111" alt="CI：Pillow + pytest + Ruff"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/许可-GPL--3.0--only-3b82f6?style=for-the-badge" alt="GPL-3.0-only"></a>
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/stargazers"><img src="https://img.shields.io/github/stars/NaiwaStudio/naiwa-pixel-stickers?style=for-the-badge&logo=github&color=f6c544" alt="GitHub 星标"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>简体中文</b> · <a href="README.ja.md">日本語</a>
</p>

<p align="center">
  <img src="readme/demo.gif" alt="奶猫踩奶、奶鼠递奶酪、奶猫玩毛线三枚微信像素动态表情" width="88%">
</p>

## 小小一只，动作要到位。240 × 240 微信动态表情。

**奶家族像素表情包** 是一套 Codex Skill：把 **奶蛙和奶家族** 做成微信动态像素 GIF。仓库里放好了角色定稿、动作节奏范例、微信导出规格，以及每次导出前的自动检查脚本。

- **现成参考**：角色定稿、动作范例、9 张代表帧视觉基线都在仓库里。
- **动作有呼吸**：踩奶一拍接一拍顺势循环；递奶酪在伸到最远处停一下，让聊天里的人看清「给你」。
- **导出有门禁**：检查 240 × 240 画布、透明背景、循环与文件大小，并对代表帧做视觉回归。
- **一句话就能开工**：照着示例说「用 `$naiwa-pixel-stickers` 做一枚奶猫踩奶……」。

| 奶猫踩奶 | 奶鼠递奶酪 | 奶猫玩毛线 |
| --- | --- | --- |
| <img src="assets/cat-knead.gif" width="144" height="144" alt="奶猫前爪交替踩奶，动作自然循环"> | <img src="assets/mouse-share.gif" width="144" height="144" alt="奶鼠双爪把奶酪递出来，伸到最远处停一下"> | <img src="assets/cat-yarn.gif" width="144" height="144" alt="奶猫拨弄毛线球"> |

<p align="center">
  <img src="readme/family.webp" alt="奶家族像素角色集合" width="72%">
</p>

## 做一枚表情

1. 把整个仓库放进 Codex 的 `~/.codex/skills/naiwa-pixel-stickers/`。
2. 在新对话里直接说，例如：

> 用 `$naiwa-pixel-stickers` 做一枚奶猫踩奶。眼睛慢慢眯起来，两只前爪轮流踩，发到聊天里也要看得清。

3. 按流程走：角色定稿 → 动作节奏 → 导出 → 检查。

- [制作流程](SKILL.md) · [角色定稿](references/models.md) · [动作与节奏](references/motion-quality.md) · [微信导出规格](references/wechat-delivery.md)
- 检查自己的导出：

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/check_gif.py assets/cat-knead.gif   # 换成自己的 GIF 路径
```

## 自动检查

```bash
python3 scripts/check_gif.py assets/cat-knead.gif
python3 scripts/check_visual.py     # 9 张代表帧基线，差异超过 0.5% 像素即失败
python3 -m pytest -q                # 脚本、帧坐标数据与视觉基线
ruff check scripts tests            # 代码风格门禁（CI）
```

- `.github/workflows/ci.yml` 在每次推送 / PR 运行 GIF 检查、视觉回归、pytest 与 Ruff。
- 替换示例动图后运行 `python3 scripts/check_visual.py --update` 重新生成基线再提交。

## 奶蛙工作室的其他作品

| 项目 | 是什么 |
| --- | --- |
| **[奶蛙宇宙 · NaiWa-Verse](https://github.com/NaiwaStudio/NaiWa-Verse)** | 2253 件藏品、13 个星座的奶蛙档案馆。 |
| **[奶蛙壁纸 · NaiWa-Wallpaper](https://github.com/NaiwaStudio/NaiWa-Wallpaper)** | Windows / Linux 桌面客户端 + Chrome / Edge 新标签页扩展。 |
| **[奶蛙的结合 · naiwa](https://github.com/NaiwaStudio/naiwa)** | 受《以撒的结合》启发的像素肉鸽，浏览器即玩。 |

做出一枚想发进聊天的表情，就去给四个项目点一颗 ⭐ 吧。

## 开源许可

原创制作说明和脚本采用 **GPL-3.0-only**（见 [LICENSE](LICENSE)）。角色原图与示例动图各有自己的授权说明，详见 [assets/NOTICE.md](assets/NOTICE.md)。奶蛙是网友对奶龙的二次创作，角色原型权利归原权利人。
