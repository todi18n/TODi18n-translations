# todi18n translations

Translations of the word lists of [todi18n](https://github.com/todi18n/TODi18n), the port of The Typing of the Dead to 33 typing languages.
This repository only collects them: a maintainer checks each file and bakes it into the game's language packs.

## How to contribute

1. In the game, open **Configuration mode**, pick your language and translate. The game shows how much is translated.
2. Press **Export**. You get `todi18n-CODE.json` (CODE = language code, e.g. `fr`, `pt-BR`).
3. Fork this repository, put the file at `submissions/CODE/todi18n-CODE.json`, open a pull request and tick the licence box.
   No git? Open an issue and attach the file (zip it if GitHub refuses the extension).

A check runs on every pull request against [`schema/todi18n-translations.schema.json`](schema/todi18n-translations.schema.json) and a few more rules (the folder matches the file's language, no key twice). Editors that read JSON Schema (VS Code with this folder open) check the file as you type. Details and the editor rules:
[docs/TRANSLATING.md](https://github.com/todi18n/TODi18n/blob/main/docs/TRANSLATING.md). Language codes:
[TRANSLATORS.md](https://github.com/todi18n/TODi18n/blob/main/TRANSLATORS.md).

Later versions of the same file replace the earlier one: send updates as another pull request to the same path.

## Licence

[MIT](LICENSE). By sending a translation you license it under the same terms. Credit is by GitHub handle, and only if you want it.
