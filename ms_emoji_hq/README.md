# ms_emoji_hq

Discord と wiki で使う画像。ゲームの図鑑・実験体一覧から取り直したもの。

| フォルダ | 中身 |
| --- | --- |
| `test_subject_v2/` | 実験体 25 体。`plain/`・`outline/` (512px)、`discord_128_*` (128px) |
| `synergy_v2/` | シナジー 46 + 習熟 17。`512/`、`discord_128/`、`names.tsv` |
| `AF_v2/` | AF 182 個。`transparent/` (512px)、`discord_128/`、`names.tsv` |
| `ms_class_emoji/` | クラスの絵文字 (旧来の切り出し) |
| `names.csv` | 絵文字名と元の名前 |
| `tools/` | 切り抜きスクリプト |

## 作り方

- 実験体: 一覧のスクショ 1 枚から `tools/test_subject_cut.py` で 25 体を切り抜く。
- シナジー・AF: 図鑑の詳細画面で ▶ を押しながら全件を撮り (`adb exec-out screencap -p`)、`tools/icon_cut.py` (シナジー、楕円の枠の外を透明に) か `tools/af_cut.py` + `tools/af_out.py` (AF、黒背景を明るさで抜く) で切り出す。
- ファイル名は、既存の Discord 絵文字名に合わせて、見た目の類似度で対応づけた。対応は各 `names.tsv`。
- AF の透明版は、暗い部分が半透明になる。明るい背景に置くと黒っぽい AF は薄く見える。
