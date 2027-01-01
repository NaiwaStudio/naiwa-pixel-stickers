<p align="center">
  <img src="readme/banner.webp" alt="Naiwa Pixel Stickers — 奶家族像素表情包" width="100%">
</p>

<p align="center">
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/version-v1.0.0-2f6b5b?style=for-the-badge" alt="バージョン v1.0.0"></a>
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/actions"><img src="https://img.shields.io/badge/CI-Pillow%20%2B%20pytest%20%2B%20Ruff-8fe28a?style=for-the-badge&logo=github&logoColor=111111" alt="CI: Pillow + pytest + Ruff"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0--only-3b82f6?style=for-the-badge" alt="GPL-3.0-only"></a>
  <a href="https://github.com/NaiwaStudio/naiwa-pixel-stickers/stargazers"><img src="https://img.shields.io/github/stars/NaiwaStudio/naiwa-pixel-stickers?style=for-the-badge&logo=github&color=f6c544" alt="GitHub スター"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <b>日本語</b>
</p>

<p align="center">
  <img src="readme/demo.gif" alt="ネコの踏み踏み、ネズミのチーズ差し出し、ネコの毛糸遊びの 3 つの動くピクセルスタンプ" width="88%">
</p>

## ちいさな体で、大きな気持ち。240 × 240 の動く WeChat スタンプ。

**Naiwa Pixel Stickers** は、**ナイワとナイワファミリー** を WeChat 用の動くピクセル GIF にするための Codex Skill です。キャラクターの設定画、動きのリズム見本、WeChat 書き出し仕様、そして書き出しを自動チェックするスクリプトを同梱しています。

- **すぐ使える参考資料** — キャラクター設定画、動きの見本、代表 9 フレームの視覚ベースライン付き。
- **呼吸するループ** — 踏み踏みは拍に合わせて繰り返し、チーズを差し出す動きは一番伸びたところで一拍止まって、チャットで「どうぞ」が伝わります。
- **書き出しチェック内蔵** — 240 × 240 キャンバス、透過背景、ループ、ファイルサイズを検査し、代表フレームの視覚回帰も実行。
- **プロンプトひとつで開始** — 「`$naiwa-pixel-stickers` でネコの踏み踏みスタンプを作って…」と頼むだけ。

| ネコ踏み踏み | ネズミがチーズを差し出す | ネコと毛糸 |
| --- | --- | --- |
| <img src="assets/cat-knead.gif" width="144" height="144" alt="前足を交互に踏み踏みするピクセルネコ、自然なループ"> | <img src="assets/mouse-share.gif" width="144" height="144" alt="チーズを前に差し出し、伸ばしきったところで止まるピクセルネズミ"> | <img src="assets/cat-yarn.gif" width="144" height="144" alt="毛糸玉で遊ぶピクセルネコ"> |

<p align="center">
  <img src="readme/family.webp" alt="ナイワファミリーのピクセルキャラクター集合" width="72%">
</p>

## スタンプを作る

1. リポジトリ全体を Codex の `~/.codex/skills/naiwa-pixel-stickers/` に置きます。
2. 新しいチャットで、たとえばこう頼みます：

> `$naiwa-pixel-stickers` でネコの踏み踏みスタンプを作って。目をゆっくり細めて、前足を交互に踏み、チャットでも見やすく。

3. 手順に沿って進行：キャラクター設定画 → 動きのタイミング → 書き出し → チェック。

- [制作フロー](SKILL.md) · [キャラクター設定](references/models.md) · [動きとリズム](references/motion-quality.md) · [WeChat 書き出し仕様](references/wechat-delivery.md)
- 書き出しチェック：

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/check_gif.py assets/cat-knead.gif   # 自分の GIF パスに置き換え
```

## 自動チェック

```bash
python3 scripts/check_gif.py assets/cat-knead.gif
python3 scripts/check_visual.py     # 代表 9 フレームのベースライン、0.5% 超の差分で失敗
python3 -m pytest -q                # スクリプト、フレーム座標、視覚ベースライン
ruff check scripts tests            # Lint（CI）
```

- `.github/workflows/ci.yml` が push / PR ごとに GIF チェック、視覚回帰、pytest、Ruff を実行。
- 見本 GIF を差し替えたら `python3 scripts/check_visual.py --update` でベースラインを更新。

## Naiwa Studio のほかの作品

| プロジェクト | 内容 |
| --- | --- |
| **[NaiWa-Verse](https://github.com/NaiwaStudio/NaiWa-Verse)** | 2,253 点のコレクションを収めたナイワ星図アーカイブ。 |
| **[NaiWa-Wallpaper](https://github.com/NaiwaStudio/NaiWa-Wallpaper)** | Windows / Linux デスクトップアプリ＋Chrome / Edge 新規タブ拡張。 |
| **[naiwa](https://github.com/NaiwaStudio/naiwa)** | 『The Binding of Naiwa』— ブラウザで遊べるピクセル・ローグライク。 |

チャットに送りたくなるスタンプができたら、リポジトリに ⭐ を。

## ライセンス

オリジナルの制作メモとスクリプトは **GPL-3.0-only**（[LICENSE](LICENSE)）。キャラクター原画と見本 GIF はそれぞれのクレジットに従います — [assets/NOTICE.md](assets/NOTICE.md)。ナイワはナイロンのファンによる二次創作であり、原キャラクターの権利は元の権利者に帰属します。
