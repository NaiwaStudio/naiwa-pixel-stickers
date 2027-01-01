<p align="center">
  <img src="readme/banner.webp" alt="Naiwa Pixel Stickers — 奶家族像素表情包" width="100%">
</p>

<p align="center">
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/version-v1.0.0-2f6b5b?style=for-the-badge" alt="Version v1.0.0"></a>
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/actions"><img src="https://img.shields.io/badge/CI-Pillow%20%2B%20pytest%20%2B%20Ruff-8fe28a?style=for-the-badge&logo=github&logoColor=111111" alt="CI: Pillow + pytest + Ruff"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0--only-3b82f6?style=for-the-badge" alt="GPL-3.0-only"></a>
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/stargazers"><img src="https://img.shields.io/github/stars/NaiwaStudio/naiwa-pixel-stickers?style=for-the-badge&logo=github&color=f6c544" alt="GitHub stars"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a>
</p>

<p align="center">
  <img src="readme/demo.gif" alt="Three animated pixel stickers: cat kneading, mouse offering cheese, cat playing with yarn" width="88%">
</p>

## Tiny frogs. Big feelings. 240 × 240 animated stickers.

**Naiwa Pixel Stickers** is a Codex Skill for turning **Naiwa and the Naiwa family** into animated pixel GIFs for WeChat. It bundles finished character model sheets, motion-rhythm examples, WeChat delivery rules, and scripts that verify every export.

- **Ready reference** — character turnarounds, motion examples and a 9-frame visual baseline included.
- **Loops that feel alive** — kneading repeats on a beat; the cheese hand-off holds for a beat so the message reads clearly in chat.
- **Export checks built in** — verifies 240 × 240 canvas, transparent background, loop flag and file size, plus visual regression on representative frames.
- **Bilingual-friendly workspace** — works with a plain prompt: *“Use $naiwa-pixel-stickers to make a cat kneading sticker…”*

| Cat kneading | Mouse offering cheese | Cat playing with yarn |
| --- | --- | --- |
| <img src="assets/cat-knead.gif" width="144" height="144" alt="Pixel cat kneading with alternating paws in a smooth loop"> | <img src="assets/mouse-share.gif" width="144" height="144" alt="Pixel mouse offering cheese forward, pausing at full reach"> | <img src="assets/cat-yarn.gif" width="144" height="144" alt="Pixel cat batting a ball of yarn"> |

<p align="center">
  <img src="readme/family.webp" alt="Naiwa pixel family lineup" width="72%">
</p>

## Make a sticker

1. Drop the whole repository into Codex at `~/.codex/skills/naiwa-pixel-stickers/`.
2. Start a new chat and ask, for example:

> Use `$naiwa-pixel-stickers` to make a cat-kneading sticker. Close the eyes slowly, alternate the two front paws, and keep it readable in chat.

3. Follow the workflow: character model sheet → motion timing → export → checks.

- [Skill workflow](SKILL.md) · [Character models](references/models.md) · [Motion & rhythm](references/motion-quality.md) · [WeChat delivery spec](references/wechat-delivery.md)
- Quick check of your export:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/check_gif.py assets/cat-knead.gif   # use your own GIF path
```

## Verify

```bash
python3 scripts/check_gif.py assets/cat-knead.gif
python3 scripts/check_visual.py     # 9 representative frames; >0.5% pixel diff fails
python3 -m pytest -q                # scripts, frame coordinates, visual baselines
ruff check scripts tests            # lint gate (CI)
```

- `.github/workflows/ci.yml` runs GIF checks, visual regression, pytest and Ruff on every push / PR.
- To refresh baselines after changing demo stickers: `python3 scripts/check_visual.py --update`.

## More from Naiwa Studio

| Project | What it is |
| --- | --- |
| **[NaiWa-Verse](https://github.com/NaiwaStudio/NaiWa-Verse)** | 2,253-asset Naiwa star atlas, origin chronicle and provenance ledger. |
| **[NaiWa-Wallpaper](https://github.com/NaiwaStudio/NaiWa-Wallpaper)** | Windows / Linux desktop client + Chrome / Edge new-tab extension with 135 wallpapers. |
| **[naiwa](https://github.com/NaiwaStudio/naiwa)** | *The Binding of Naiwa* — a fan-made pixel roguelike playable in your browser. |

If this skill helps you make a sticker worth sending, drop a ⭐ on the repos.

## Licence

Original production notes and scripts are **GPL-3.0-only** (see [LICENSE](LICENSE)). Character originals and demo GIFs keep their own credits — see [assets/NOTICE.md](assets/NOTICE.md). Naiwa is a fan re-creation of Nailong; rights to the original character belong to the original rights holders.
