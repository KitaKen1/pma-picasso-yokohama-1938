[日本語](../README.ja.md) · [English](../README.md)

# 照合方法 / How to check the photographs

[候補5枚の表裏](photographs.csv)と[書簡3通](letters.csv)を分けて記録した。各写真はフィラデルフィア美術館アレンスバーグ文書の原資料番号で追える。末尾のコマ番号 001 は表、002 は裏。書簡の場合は別で、10月24日付の第2コマは封筒である。写真の年・寸法・価格欄は目視による仮読である。

1. [プッツェル索引](https://pmalibrary.libraryhost.com/agents/people/2318?page=2)のうちピカソが関係する第61箱の5件を抽出。[シモン画廊の索引](https://pmalibrary.libraryhost.com/agents/corporate_entities/1950)と突き合わせた。館の索引は同じ写真裏に基づく可能性があり、独立した二重の証明とは数えない。
2. [書簡](https://iiif.duchamparchives.org/iiif/2/WLA_B015_F032_001_001/740,2035,4170,1805/890,/0/default.jpg)から3点と追加のタイル、裏の3項目、小品の色メモの欠落、左下の献辞を読み、同じ5枚すべてを照合。F057は裏書で価格らしい数字が寸法より先に来る。F060の最初の寸法値は上書きのため保留。
3. 印画の折れ線は厚みや封筒の関係を調べる手掛かり。F056・057・059は縦、F060は横。スキャンの縮尺と物理寸法が未確認なので、封筒に入ることの証明には使っていない。F058は中央の明瞭な線が見えない。

## Image check

The [five print records](photographs.csv) and [three letters](letters.csv) are transcriptions and observations. The last digits of a scan identify the view, not an extra enclosure. The two catalogue indexes may derive from the same physical markings. They are useful for checking completeness, not independent confirmations. Neither the common folds nor the digital pixel counts establish the size of the envelope or the original grouping.

Use Python 3.9 or later with NumPy and Pillow 9.1+ and run from the repository root. For independent research using the four published views, the online option needs curl. It reads them in memory and writes only numeric output.

```sh
python3 evidence/compare.py --online
```

Alternatively run `python3 evidence/compare.py --local PATH` on matching reader-supplied files named F059.jpg, Yokohama.jpg, F056.jpg and APPH14266.jpg. See [the script](compare.py) for URLs, dimensions and crop boundaries. Current values were obtained with Pillow 11.3.0 and NumPy 2.0.2. Do not redistribute the source images with the code.

- Retain the painted rectangle of F059 and the four panels of F056. The Paris print shows the tile without the stand. The Yokohama source is the collection’s 143 × 180 color image. Frame boundaries are manual. No local warping or search over alignments.
- Convert to 8-bit luminance and resample each pair to 143 × 180 or 160 × 160 using Lanczos, then smooth with a 1.2-pixel Gaussian blur. Omit the outer four pixels and pixels within three pixels of the vertical centerline to reduce frame and fold effects.
- The first score is the Pearson correlation of gray levels. The second is the cosine between signed image gradients. The 16 local gradient cosines run row by row, from upper left. [Raw output](comparison.csv) includes reflection and rotation controls.
- These controls test orientation only. They do not rule out another print, a reproduction or a close copy. They cannot establish authorship, authenticity, date, ownership, the identity of a physical print, or a particular mailing.

## 数値の読み方

明暗の相関と、輪郭付近の明暗変化の向き・強さを示す勾配のコサイン類似度は異なる指標である。4行4列の値は後者。左右反転と180度回転は向きを変えた対照であり、別作品との誤一致率を測る実験ではない。写真の来歴や同封の証明には使わない。
