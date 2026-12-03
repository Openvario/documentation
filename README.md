# Documentation for the OpenVario Project

## Markdown documentation (primary)

The documentation tree is under [`docs/`](docs/):

- [Manufacturing](docs/manufacturing/)
- [Assembly](docs/assembly/)
- [Installation](docs/installation/)
- [User guide](docs/user-guide/)

Tone and language for edits: [`.cursor/rules/documentation-tone.mdc`](.cursor/rules/documentation-tone.mdc).

The Markdown tree is also built as a website with
[MkDocs Material](https://squidfunk.github.io/mkdocs-material/)
(config: [`mkdocs.yml`](mkdocs.yml),
requirements: [`requirements-site.txt`](requirements-site.txt)):

```sh
pip install -r requirements-site.txt
mkdocs serve   # local preview
```

[pre-commit](https://pre-commit.com/) runs Prettier and the strict MkDocs
build; install the hooks with `pre-commit install`.

Pushes to `master` deploy to https://openvario.de/documentation/ over FTP
(the same setup as the [website](https://github.com/Openvario/website)),
via GitHub Actions.

## LaTeX PDFs

Legacy LaTeX PDFs require:

```sh
sudo apt install make texlive-latex-extra texlive-plain-generic imagemagick
```

Build:

```sh
make pdf
```

This builds `ug_openvario`, `dev_openvario`, and `release_notes` into each
project’s `output/` directory.
