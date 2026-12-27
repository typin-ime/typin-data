# 大家做的詞庫

[English](README.md) · 繁體中文

這裡的詞庫誰都可以寫、可以分享，[Typin 網站](https://typin-ime.github.io/packs/)會列出來給大家下載。下載後，到「Typin 設定」›「詞庫」按「選擇檔案」就能用。

## 1. 寫一個文字檔

用記事本就可以。詞一行一個：

```text
# 名稱：台灣小吃

## 夜市
# 代表詞：地瓜球 大腸包小腸 藥燉排骨
地瓜球
大腸包小腸
藥燉排骨

## 早餐店
鐵板麵
米漿 ㄇㄧˇ ㄐㄧㄤ
```

| 寫法 | 意思 |
|---|---|
| `# 名稱：` | 詞庫的名稱，一定要寫，最多 12 個字 |
| `## 夜市` | 從這裡開始是一個小詞庫，可以單獨開關。詞不多就不用分 |
| `# 代表詞：` | 可以不寫。挑幾個詞，讓人一看就知道這個小詞庫有什麼 |
| 其他每一行 | 一個詞，2 到 10 個中文字，不能有英文或數字 |

注音會自動標好，標錯時才要自己寫在詞的後面，像上面的「米漿」。

## 2. 自己先試一次

在「Typin 設定」›「詞庫」按「選擇檔案」匯入，看看名稱和小詞庫對不對，打幾個詞試試。沒辦法匯入的詞會列在匯入後的檔案最後，按「開啟資料夾」或「開啟檔案」就看得到。

## 3. 送出

要有 [GitHub](https://github.com/signup) 帳號，免費。

1. 打開[新增檔案的頁面](https://github.com/typin-ime/typin-data/new/main/community)。GitHub 請你 fork 時，按「Fork this repository」。
2. 檔名用英文小寫，字和字之間用 `-`，例如 `taiwan-snacks.txt`。
3. 把詞庫的內容貼上，按「Commit changes」，再按「Propose changes」。
4. 按「Create pull request」。標題用英文，例如 `feat(community): add a list of night market snacks`；不會寫就先寫詞庫的名稱，我們會幫你改。

我們看過以後就會合併，下次更新網站時會出現在詞庫市集。

## 送出就是免費給大家用

送出詞庫，就是用 [CC0 1.0](../LICENSES/CC0-1.0.txt) 釋出：任何人都可以使用、修改、再分享，不用問你，也不用寫出你的名字。檔案裡不用寫授權。

所以詞要**自己挑**。從網站、書或別的詞庫整份複製來的不能收，因為那不是你能送出去的。也請不要放一般人的姓名、髒話、罵人的話，以及色情或政治的詞。

## 沒空寫？

[許個願](https://github.com/typin-ime/typin-data/issues/new?template=3-wish.yml)，說說你想要什麼主題。

完整的格式見[主題詞庫格式](https://github.com/typin-ime/typin/blob/main/docs/phrase-packs.md)。
