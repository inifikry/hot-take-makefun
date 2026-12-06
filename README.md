[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/inifikry/hot-take-makefun/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/inifikry/hot-take-makefun/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
# Hot Take

Satu baris, satu kalimat, tanpa hedging: take paling kontroversial tapi benar
tentang AI coding agents.

> AI coding agents did not replace junior developers; they replaced the senior who merges a diff without reading it.

Klaimnya spesifik dan bisa diperdebatkan: bukan soal AI secara umum, melainkan
kebiasaan nyata di tim yang memakai AI coding agent, yaitu merge diff hasil
agent tanpa membacanya. Agen menulis diff besar dengan cepat; engineer yang
melewatkan review pada dasarnya menyerahkan kepemilikan kode ke mesin, dan
itulah yang sesungguhnya tergantikan: bukan junior, melainkan senior yang
berhenti membaca.

## Menjalankan

```sh
python3 main.py
```

Program menulis satu baris ke `/output/entry.txt`. Deterministik: output sama
persis setiap run. Python standard library saja, tanpa dependensi.
