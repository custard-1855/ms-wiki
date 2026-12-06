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

## 魔法の撮り方 (2026-12-06)

- 魔法 (図鑑の 1 つ目のタブ): 詳細画面に ▶ が無い。一覧の各マスをタップして撮り、スクロールして繰り返す (`tools/magic_capture.sh`)。
  詳細ダイアログは高さが魔法ごとに違うので、✕ の位置はダイアログ上端 (背景の暗さが変わる位置) から +133px で決める。外側のタップでは閉じない。
  スクロール量が一定でないので、同じマスを複数回撮る。名前の書き起こしで重複を除く (約 55 種)。
- 融合魔法 (2 つ目のタブ): 詳細画面に ◀ ▶ がある (▶ は x=925, y=1370)。◀ で先頭に戻ってから ▶ で送る (`tools/magic_fusion_capture.sh`、63 種)。
  絵が動いて画面が毎回少し違うので、終端を画面の一致では判定できない。▶ が灰色になったら末尾 (ソウルブレード)。
- 素材: `magic_v2/captures/` (魔法)、`magic_v2/fusion_captures/` (融合魔法、アイコン部分のみ)、名前は `magic_v2/names.tsv`・`fusion_names.tsv`。
