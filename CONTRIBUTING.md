# Contributing

Thank you for helping with Typin's data. You do not have to change any files: reporting a wrong reading or name is just as useful.

## Reporting problems

[Open an issue](https://github.com/typin-ime/typin-data/issues/new/choose) in Chinese or English. For a name, add a link that shows it is the one used in Taiwan, such as the licensed publisher or distributor.

Problems with the program itself belong in [typin](https://github.com/typin-ime/typin/issues/new/choose).

## Adding your own list

The easiest way to add words on a new subject is a list in `community/`: one text file, split into small packs if you like, with no tools to install. [community/README.en.md](community/README.en.md) shows the format. Pick the words yourself: sharing a list releases it under CC0 1.0. Leave out swear words, insults, and sexual or political terms.

## Changing the official packs

Edit `packs/slang/slang.txt` directly, one word and its reading per line. Leave out swear words, insults, and sexual or political terms.

The other packs are generated, so an edit to their files in `packs/` is lost the next time it is built. Correct the source instead, or change the rules in [`ime-tools`](https://github.com/typin-ime/typin/blob/main/docs/official-packs.md), and then rebuild the pack as described in the [README](README.md#rebuilding-a-pack).

## Language

| Where | Language |
|---|---|
| Commits, branches, pull requests, reviews, documentation | English, quoting Chinese entries where needed |
| Issues | Chinese or English |
| Entries | Traditional Chinese, as used in Taiwan |

## Commits

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):

```text
<type>(<scope>): <subject>

<body>
```

| Type | Use for |
|---|---|
| `feat` | A new pack or new entries |
| `fix` | A wrong entry, reading or name |
| `data` | A regenerated pack or a refreshed snapshot |
| `docs` | Documentation |
| `refactor` | Moving or restructuring without changing the data |
| `ci`, `chore` | Automation and maintenance |
| `revert` | Undoing an earlier commit |

- The scope is the pack or source, such as `anime-games`. Leave it out for repository-wide changes.
- The subject is imperative, starts in lower case and has no trailing period. The whole header is at most 72 characters.
- The body says what changed and why, wrapped at 72 characters. Data changes name the source, the snapshot date and its SHA-256.
- Breaking format changes add `!` after the type or scope and a `BREAKING CHANGE:` footer.
- Keep one logical change per commit.

Example:

```text
data(anime-games): refresh snapshot to 2027-01-15

Pick up titles licensed in Taiwan since the previous snapshot.

Snapshot SHA-256: <sha256>
```

## Pull requests

1. Branch from `main` as `<type>/<short-kebab-description>`, such as `fix/wrong-reading`.
2. Give the pull request a title in the commit format. It becomes the commit message, because pull requests are squash-merged.
3. Fill in the template, and say which entries change.

The `check` job has to pass before merging. It checks the format of the packs and lists, not whether a reading is right. To run it yourself, with Python and nothing else to install:

```sh
python .github/scripts/check.py
```

Nobody pushes to `main` directly.

## Data sources

Every entry must come from a source whose license allows redistribution and modification. Non-commercial, no-derivatives and unclearly licensed sources cannot be accepted. Record the source and license in the pack header. Lists in `community/` are the exception: they hold only words picked by their authors, and need no such header.

## Conduct

The [code of conduct](https://github.com/typin-ime/typin/blob/main/CODE_OF_CONDUCT.md) of Typin applies here too.

## License

By contributing, you agree that your contribution is licensed under the license of the files it changes, as listed in the [README](README.en.md#licenses). For lists in `community/` that is CC0 1.0.
