<p align="center"><img src=".github/logo.svg" width="72" alt=""></p>
<h1 align="center">typin-data</h1>
<p align="center">Typin 注音輸入法的主題詞庫</p>
<p align="center"><a href="https://github.com/typin-ime/typin">Typin</a>&emsp;<a href="https://typin-ime.github.io/packs/">詞庫市集</a>&emsp;<a href="community/README.md">分享詞庫</a>&emsp;<a href="https://github.com/typin-ime/typin-data/issues/new?template=3-wish.yml">許願</a>&emsp;<a href="README.en.md">English</a></p>

三個官方詞庫在安裝 Typin 時就有了，不用另外下載。這裡放的是它們的檔案，以及做出它們的原始資料。

## 有哪些詞庫

| 詞庫 | 例子 | 內容 |
|---|---|---|
| [動漫與遊戲](packs/anime-games/) | 阿姆羅、皮卡丘、林克 | 作品、角色與招式，21,494 個詞，依作品分成 36 個小詞庫 |
| [台灣地名與路名](packs/taiwan-places/) | 福興路、漁港路、站前路 | 縣市、鄉鎮市區、村里與道路，23,616 個 |
| [流行語](packs/slang/) | 不揪、尊嘟假嘟、歸剛欸 | 網路和生活裡常說的詞，257 個，自己整理的 |
| [大家做的詞庫](community/) | 地瓜球、大腸包小腸 | 不會跟著 Typin 安裝，到[詞庫市集](https://typin-ime.github.io/packs/)挑喜歡的下載 |

## 一起做

- **分享你的詞庫**：寫一個文字檔就好，不用裝工具。[看怎麼做](community/README.md)
- **想要某個主題**：[許個願](https://github.com/typin-ime/typin-data/issues/new?template=3-wish.yml)
- **注音或名稱有錯**：[告訴我們](https://github.com/typin-ime/typin-data/issues/new?template=1-wrong-entry.yml)
- **詞庫裡少了詞**：[告訴我們](https://github.com/typin-ime/typin-data/issues/new?template=2-missing-words.yml)
- **想改這裡的資料**：看 [CONTRIBUTING.md](CONTRIBUTING.md)（英文）

輸入法本身的問題，請到 [typin](https://github.com/typin-ime/typin/issues/new/choose) 回報。

## 用哪個名稱

只收台灣用的名稱。其他地區的譯名不收，也不當成別名；沒辦法確定的放在 `<詞庫>.pending.tsv`。

## 給開發者

### 檔案

| 位置 | 內容 |
|---|---|
| `packs/` | 官方詞庫 |
| `community/` | 大家做的詞庫 |
| `sources/anime-games/` | 動漫與遊戲的原始資料，2026-12-23 取得；作品之間的關係是 2026-12-25 |
| `sources/taiwan-places/` | 台灣地名與路名的原始資料，2026-12-26 取得 |

`packs/` 裡，每個詞庫有這些檔案：

| 檔案 | 內容 |
|---|---|
| `<詞庫>-<小詞庫>.txt`，只有一個時是 `<詞庫>.txt` | 詞庫本身，一行一個詞和它的注音。開頭寫著名稱、版本、來源、授權與群組。同一個詞可以出現在好幾個小詞庫 |
| `<詞庫>.NOTICE.txt` | 授權與出處；用到維基百科時，列出每一頁的版本。轉散布詞庫時一定要附上 |
| `<詞庫>.pending.tsv` | 還不確定是不是台灣用的名稱，沒有收進詞庫 |
| `<詞庫>.dropped.tsv` | 沒有收的名稱與原因 |
| `<詞庫>.readings.txt` | 注音不確定或標不出來的詞，等人檢查 |

`sources/anime-games/`：

| 檔案 | 內容 |
|---|---|
| `items.tsv` | Wikidata 的項目與名稱 |
| `rules.tsv` | 中文維基百科的地區用詞轉換規則，附頁面版本 |
| `surnames.txt` | Wikidata 的日本姓氏 |
| `STPhrases.txt`、`STCharacters.txt`、`TWVariants.txt` | OpenCC 的字典，沒有改過 |
| `series.tsv` | 每個 Wikidata 項目屬於哪個作品或系列 |
| `source.tsv` | 取得日期、OpenCC 版本與這份資料的 SHA-256 |

`sources/taiwan-places/`：

| 檔案 | 內容 |
|---|---|
| `places.tsv` | 縣市、鄉鎮市區與村里，來自內政部國土測繪中心 |
| `roads.tsv` | 各鄉鎮市區的道路，來自內政部戶政司 |
| `source.tsv` | 取得日期、路名資料的版本與這份資料的 SHA-256 |

### 重新做出詞庫

流行語（`packs/slang/slang.txt`）是手寫的，直接改就好。其他詞庫由工具產生，不要直接改檔案。先準備好 Typin 的原始碼和 `data/base.dict`，再執行：

```sh
cargo run --release -p ime-tools -- build-pack --source <typin-data>/sources/anime-games --out <typin-data>/packs/anime-games
cargo run --release -p ime-tools -- build-places --source <typin-data>/sources/taiwan-places --out <typin-data>/packs/taiwan-places
```

原始資料和基礎詞庫一樣時，做出來的檔案也會一樣。

要在自己編譯的 Typin 裡使用，`packs/` 裡的每個資料夾各執行一次：

```sh
cargo run --release -p ime-tools -- install-packs --from <typin-data>/packs/anime-games
```

## 授權

| 資料 | 授權 |
|---|---|
| `packs/anime-games/` | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| `sources/*/rules.tsv`（中文維基百科） | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| `sources/*/items.tsv`、`sources/*/series.tsv`、`sources/*/surnames.txt`（Wikidata） | [CC0 1.0](LICENSES/CC0-1.0.txt) |
| `sources/*/STPhrases.txt`、`STCharacters.txt`、`TWVariants.txt`（[OpenCC](https://github.com/BYVoid/OpenCC)） | [Apache-2.0](LICENSES/Apache-2.0.txt) |
| `packs/slang/` | [CC0 1.0](LICENSES/CC0-1.0.txt) |
| `community/` | [CC0 1.0](LICENSES/CC0-1.0.txt) |
| `packs/taiwan-places/`、`sources/taiwan-places/`（內政部） | [政府資料開放授權條款－第 1 版](https://data.gov.tw/license) |
