# typin-data

Phrase packs for [Typin](https://github.com/typin-ime/typin), an offline Zhuyin (Bopomofo) input method for Taiwan, together with the source snapshots most of them are built from.

Code and data are kept apart on purpose: the engine is MIT OR Apache-2.0, while the data here keeps the licenses of its sources.

To install a pack group, run this in a checkout of Typin, then choose the packs in 「Typin 設定」 › 「詞庫」:

```sh
cargo run --release -p ime-tools -- install-packs --from <typin-data>/packs/anime-games
```

Use `packs/taiwan-places` for the pack of Taiwanese places and roads, or `packs/slang` for the pack of slang.

## Contents

| Path | Contents |
|---|---|
| `packs/anime-games/` | Works, characters and moves from anime, manga and games: 21,494 phrases in 36 packs, one per series |
| `packs/taiwan-places/` | Counties, towns, villages and roads of Taiwan: 23,616 names in one pack |
| `packs/slang/` | Slang used online and in daily life in Taiwan: 257 words in one pack, written by hand |
| `community/` | Lists written by contributors, to download and import. See [how to add one](community/README.md) |
| `sources/anime-games/` | The snapshot the packs are generated from, taken on 2026-12-23, with relations between works from 2026-12-25 |
| `sources/taiwan-places/` | The snapshot of government data the places are generated from, taken on 2026-12-26 |

Files of a pack group:

| File | Contents |
|---|---|
| `<group>-<pack>.txt`, or `<group>.txt` for a single pack | A phrase pack: one phrase and its Zhuyin reading per line. The header records name, version, sources, license and group. A phrase can be in several packs of a group |
| `<group>.NOTICE.txt` | License and attribution, including the revision of every Wikipedia page used, if any. Must accompany the packs when they are redistributed |
| `<group>.pending.tsv` | Names not confirmed to be the Taiwanese ones. Not part of any pack |
| `<group>.dropped.tsv` | Names left out of the pack, with the reason |
| `<group>.readings.txt` | Phrases with uncertain or missing readings, for review |

Files of the `anime-games` snapshot:

| File | Contents |
|---|---|
| `items.tsv` | Wikidata items and their labels |
| `rules.tsv` | Regional wording rules from Chinese Wikipedia, with page revisions |
| `surnames.txt` | Japanese surnames from Wikidata |
| `STPhrases.txt`, `STCharacters.txt`, `TWVariants.txt` | OpenCC dictionaries, unmodified |
| `series.tsv` | Which work or series each Wikidata item belongs to |
| `source.tsv` | Snapshot dates, OpenCC version and SHA-256 of the snapshot |

Files of the `taiwan-places` snapshot:

| File | Contents |
|---|---|
| `places.tsv` | Counties, towns and villages, from the National Land Surveying and Mapping Center |
| `roads.tsv` | Roads by town, from the Department of Household Registration |
| `source.tsv` | Snapshot date, edition of the road list and SHA-256 of the snapshot |

## Naming policy

Packs contain only the names used in Taiwan. Names from other regions are left out, even as aliases, and names that cannot be confirmed go to `<group>.pending.tsv`.

## Rebuilding a pack

`packs/slang/slang.txt` is written by hand and has no source snapshot. The other packs are generated, not edited by hand. In a checkout of Typin that has a base dictionary at `data/base.dict`, run:

```sh
cargo run --release -p ime-tools -- build-pack --source <typin-data>/sources/anime-games --out <typin-data>/packs/anime-games
cargo run --release -p ime-tools -- build-places --source <typin-data>/sources/taiwan-places --out <typin-data>/packs/taiwan-places
```

The same snapshot and base dictionary always produce the same files.

## Licenses

| Data | License |
|---|---|
| `packs/anime-games/` | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| `sources/*/rules.tsv` (Chinese Wikipedia) | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| `sources/*/items.tsv`, `sources/*/series.tsv`, `sources/*/surnames.txt` (Wikidata) | [CC0 1.0](LICENSES/CC0-1.0.txt) |
| `sources/*/STPhrases.txt`, `STCharacters.txt`, `TWVariants.txt` ([OpenCC](https://github.com/BYVoid/OpenCC)) | [Apache-2.0](LICENSES/Apache-2.0.txt) |
| `packs/slang/` | [CC0 1.0](LICENSES/CC0-1.0.txt) |
| `community/` | [CC0 1.0](LICENSES/CC0-1.0.txt) |
| `packs/taiwan-places/`, `sources/taiwan-places/` (Ministry of the Interior, Taiwan) | [Open Government Data License, version 1.0](https://data.gov.tw/license) |

## Help and contributing

- Wrong readings and names, missing words, or a list you wish for: [open an issue](https://github.com/typin-ime/typin-data/issues/new/choose), in Chinese or English.
- Problems with the program: report them in [typin](https://github.com/typin-ime/typin/issues/new/choose).
- Changing the data: see [CONTRIBUTING.md](CONTRIBUTING.md).
