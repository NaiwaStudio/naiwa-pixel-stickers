# 奶家族像素表情包

给《奶蛙的结合》和奶家族谱里的角色做微信动态表情。这套 Codex Skill 收录了角色定稿、动作范例和 GIF 检查脚本，适合做新表情，也适合拿已有动图回来改动作或查杂色。

| 奶猫踩奶 | 奶鼠递奶酪 |
| --- | --- |
| <img src="assets/cat-knead.gif" width="144" height="144" alt="奶猫前爪交替踩奶，动作自然循环"> | <img src="assets/mouse-share.gif" width="144" height="144" alt="奶鼠双爪把奶酪递出来，在伸到最远处停一下"> |

踩奶是一拍接一拍的动作，下一轮顺势接上。奶鼠递奶酪则在伸出手时停一下，让聊天里的人看清它在说「给你」。

## 做一枚表情

把整个仓库放在 Codex 的 `~/.codex/skills/naiwa-pixel-stickers/` 目录下。比如，想试做奶猫踩奶时，可以在新对话里输入下面这句话。

> 用 $naiwa-pixel-stickers 做一枚奶猫踩奶。眼睛慢慢眯起来，两只前爪轮流踩，发到聊天里也要看得清。

从角色定稿开始画，再按动作选择自然循环或在结尾停一拍。制作流程、可用原图和微信投稿尺寸都在仓库里。[制作流程](SKILL.md) · [角色定稿](references/models.md) · [动作与节奏](references/motion-quality.md) · [微信导出规格](references/wechat-delivery.md)

## 给四个奶蛙项目点 Star

如果这套像素表情让你做出一枚能用的奶蛙，去 GitHub 给四个项目各点一颗 Star：[奶蛙宇宙](https://github.com/NaiwaStudio/NaiWa-Verse)、[奶蛙壁纸](https://github.com/NaiwaStudio/NaiWa-Wallpaper)、[像素游戏](https://github.com/NaiwaStudio/naiwa)、[像素表情技能](https://github.com/NaiwaStudio/naiwa-pixel-stickers)。

Star 是公开的收藏，不用打赏，也不用注册新账号。

## 检查导出的 GIF

在仓库目录运行下面两行，就能用自带的奶猫样例试一次。检查脚本会核对 240 × 240 的画布、透明背景、循环和文件大小。把最后的路径换成自己的 GIF 即可。

```sh
python -m pip install -r requirements-dev.txt
python scripts/check_gif.py assets/cat-knead.gif
```

## 自动检查

仓库自带三类检查，改动脚本或示例素材后一起跑：

```sh
python scripts/check_gif.py assets/cat-knead.gif
python scripts/check_visual.py     # 9 张代表帧基线，差异超过 0.5% 像素即失败
python -m pytest -q                # 检查脚本、帧坐标数据与视觉基线
```

- `scripts/check_visual.py` 对三枚 240×240 示例动图的第 1、中间、最后帧做像素对比，图库在 `tests/baselines/`；替换示例动图后运行 `python scripts/check_visual.py --update` 重新生成基线再提交。
- `.github/workflows/ci.yml` 在每次推送和 PR 时安装 Pillow + pytest，依次运行 GIF 检查、视觉回归与测试套件。

原创制作说明和脚本采用 GPLv3。角色原图和示例动图各有自己的授权说明。[开源协议](LICENSE) · [素材说明](assets/NOTICE.md)
