# Community lists

English · [繁體中文](README.zh-TW.md)

Phrase lists that anyone can write and share. The website of Typin lists them for download. Typin does not install them by itself: download a file, then choose 「Typin 設定」 › 「詞庫」 › 「選擇檔案」.

## Adding a list

Add one UTF-8 text file, named in lower case with hyphens, such as `community/taiwan-snacks.txt`:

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

| Line | Meaning |
|---|---|
| `# 名稱：` | Name of the list, at most 12 characters |
| `## <name>` | Starts a small pack. People can turn each one on or off. Leave these out if the list does not need splitting |
| `# 代表詞：` | Optional, under a `##` line: a few words that show what the small pack holds |
| Everything else | One word per line, 2 to 10 Han characters. Typin adds the Zhuyin; write it after the word only when Typin gets it wrong |

The name is required here. Before opening a pull request, import the file and check that it shows up as you expect. Words that could not be imported are listed at the end of the imported files, which 「開啟資料夾」 or 「開啟檔案」 shows.

## Sharing means giving it to everyone

By adding a list you release it under [CC0 1.0](../LICENSES/CC0-1.0.txt): anyone may use, change and share it, and nobody has to ask or credit you. You do not write a license in the file.

So pick the words yourself. A list copied from a website, a book or another dictionary cannot be accepted, because it is not yours to give away. Leave out names of private people, swear words, insults, and sexual or political terms.

The full rules are in the [pack format](https://github.com/typin-ime/typin/blob/main/docs/phrase-packs.md) (in Chinese).