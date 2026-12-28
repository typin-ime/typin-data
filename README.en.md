<p align="center"><img src=".github/logo.svg" width="72" alt=""></p>
<h1 align="center">typin-data</h1>
<p align="center">Phrase packs for Typin, an offline Zhuyin (Bopomofo) input method for Taiwan</p>
<p align="center"><a href="https://github.com/typin-ime/typin">Typin</a>&emsp;<a href="https://typin-ime.github.io/packs/">Pack page (Chinese)</a>&emsp;<a href="community/README.en.md">Share a list</a>&emsp;<a href="https://github.com/typin-ime/typin-data/issues/new?template=3-wish.yml">Wish</a>&emsp;<a href="README.md">繁體中文</a></p>

The installer of Typin already includes the three official packs. This repository keeps their files and the source data they are built from.

## Phrase packs

| Pack | Contents |
|---|---|
| [Anime and games](packs/anime-games/) | Works, characters and moves: 21,494 phrases in 36 packs, one per series |
| [Taiwanese places and roads](packs/taiwan-places/) | Counties, towns, villages and roads: 23,616 names |
| [Slang](packs/slang/) | Words used online and in daily life in Taiwan: 257 words, written by hand |
| [Lists made by users](community/) | Not installed with Typin. Get them from the [website](https://typin-ime.github.io/packs/) (in Chinese) |

## Taking part

- **Share a list**: write one text file, with no tools to install. See [how to do it](community/README.en.md).
- **Wish for a list**: [tell us the subject](https://github.com/typin-ime/typin-data/issues/new?template=3-wish.yml).
- **Report** a [wrong reading or name](https://github.com/typin-ime/typin-data/issues/new?template=1-wrong-entry.yml), or [missing words](https://github.com/typin-ime/typin-data/issues/new?template=2-missing-words.yml).
- **Change the data**: see [CONTRIBUTING.md](CONTRIBUTING.md).

Problems with the program itself go to [typin](https://github.com/typin-ime/typin/issues/new/choose).

## Naming policy

Packs contain only the names used in Taiwan. Names from other regions are left out, even as aliases, and names that cannot be confirmed go to `<group>.pending.tsv`.

## For developers

### Files

| Path | Contents |
|---|---|
| `packs/` | The official packs |
| `community/` | Lists written by contributors |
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

### Rebuilding a pack

`packs/slang/slang.txt` is written by hand and has no source snapshot. The other packs are generated, not edited by hand. In a checkout of Typin that has a base dictionary at `data/base.dict`, run:

```sh
cargo run --release -p ime-tools -- build-pack --source <typin-data>/sources/anime-games --out <typin-data>/packs/anime-games
cargo run --release -p ime-tools -- build-places --source <typin-data>/sources/taiwan-places --out <typin-data>/packs/taiwan-places
```

The same snapshot and base dictionary always produce the same files.

To use packs in a build of your own, run this in a checkout of Typin, once for each folder in `packs/`:

```sh
cargo run --release -p ime-tools -- install-packs --from <typin-data>/packs/anime-games
```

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
