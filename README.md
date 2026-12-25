# typin-data

Phrase packs for [Typin](https://github.com/typin-ime/typin), an offline Zhuyin (Bopomofo) input method for Taiwan, together with the source snapshots they are built from.

Code and data are kept apart on purpose: the engine is MIT OR Apache-2.0, while the data here keeps the licenses of its sources.

To use a pack, import its `<pack>.txt` file in 「Typin 設定」 › 「詞庫」.

## Contents

| Path | Contents |
|---|---|
| `packs/anime-games/` | Works, characters and moves from anime, manga and games: 21,502 phrases |
| `sources/anime-games/` | The snapshot the pack is generated from, taken on 2026-12-23 |

Files of a pack:

| File | Contents |
|---|---|
| `<pack>.txt` | The phrase pack: one phrase and its Zhuyin reading per line. The header records name, version, sources and license |
| `<pack>.NOTICE.txt` | License and attribution, including the revision of every Wikipedia page used. Must accompany the pack when it is redistributed |
| `<pack>.pending.tsv` | Names not confirmed to be the Taiwanese ones. Not part of the pack |
| `<pack>.readings.txt` | Phrases with uncertain or missing readings, for review |

Files of a snapshot:

| File | Contents |
|---|---|
| `items.tsv` | Wikidata items and their labels |
| `rules.tsv` | Regional wording rules from Chinese Wikipedia, with page revisions |
| `surnames.txt` | Japanese surnames from Wikidata |
| `STPhrases.txt`, `STCharacters.txt`, `TWVariants.txt` | OpenCC dictionaries, unmodified |
| `source.tsv` | Snapshot date, OpenCC version and SHA-256 of the snapshot |

## Naming policy

Packs contain only the names used in Taiwan. Names from other regions are left out, even as aliases, and names that cannot be confirmed go to `<pack>.pending.tsv`.

## Rebuilding a pack

Packs are generated, not edited by hand. In a checkout of Typin that has a base dictionary at `data/base.dict`, run:

```sh
cargo run --release -p ime-tools -- build-pack --source <typin-data>/sources/anime-games --out anime-games.txt
```

The same snapshot and base dictionary always produce the same files.

## Licenses

| Data | License |
|---|---|
| `packs/` | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| `sources/*/rules.tsv` (Chinese Wikipedia) | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| `sources/*/items.tsv`, `sources/*/surnames.txt` (Wikidata) | [CC0 1.0](LICENSES/CC0-1.0.txt) |
| `sources/*/STPhrases.txt`, `STCharacters.txt`, `TWVariants.txt` ([OpenCC](https://github.com/BYVoid/OpenCC)) | [Apache-2.0](LICENSES/Apache-2.0.txt) |

## Help and contributing

- Wrong readings and names, or missing words: [open an issue](https://github.com/typin-ime/typin-data/issues/new/choose), in Chinese or English.
- Problems with the program: report them in [typin](https://github.com/typin-ime/typin/issues/new/choose).
- Changing the data: see [CONTRIBUTING.md](CONTRIBUTING.md).
