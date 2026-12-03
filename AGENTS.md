# Agent rules for the OpenVario documentation

This repository holds the OpenVario project documentation. The Markdown tree
under `docs/` is the single source; it is published as an MkDocs Material site
at https://openvario.de/documentation/ (deployed over FTP on pushes to
`master`, same mechanism as the [website](https://github.com/Openvario/website)).

## Tone and language

Follow [`.cursor/rules/documentation-tone.mdc`](.cursor/rules/documentation-tone.mdc).
In short:

- Write like a technical install / user manual: impersonal, direct, imperative
  instructions ("Connect the power port…").
- No AI-flavored filler: no em-dash-heavy prose, no "delve" / "leverage" /
  "seamlessly", no rhetorical questions, no cheerleading ("You'll want to…",
  "Just plug in…"), no emoji, no marketing adjectives.
- State facts, limits, and procedures. Do not narrate the reader's intent.
- Do not invent specifications, certifications, ratings, or part numbers that
  are not in project sources.

## Structure

- Nav order is Manufacturing, Assembly, Installation, User guide, Developer —
  defined explicitly in `mkdocs.yml`. Keep it when adding pages.
- Each section has a `README.md` as its landing page; pages start with what
  they cover, then notices, then procedure or tables.
- Cross-link related pages instead of duplicating long tables (pinouts,
  dimensions, checklists).

## Site conventions

- Build and preview with the repo virtualenv:

  ```sh
  pip install -r requirements-site.txt   # or use .venv-site if present
  mkdocs build --strict                  # must pass before committing
  mkdocs serve                           # local preview
  ```

- pre-commit runs Prettier and the strict build on every commit; install it
  with `pre-commit install` and run `pre-commit run --all-files` after bulk
  edits.

- Use links that resolve both on GitHub and in the built site: relative links,
  `README.md` targets instead of directory URLs.
- Styling (palette, fonts, logo) mirrors openvario.de: fonts live in
  `docs/assets/fonts/`, overrides in `docs/stylesheets/openvario.css`. Change
  these only to stay consistent with the website.
- Do not hand-edit anything under `site/`; it is generated and gitignored.

## Generated and vendored files

- BOM CSVs under `docs/manufacturing/bom/<revision>/` are converted from the
  published xlsx/xls spreadsheets. Regenerate them rather than hand-editing,
  and update both together when the source changes.
- Panel cutout templates (`docs/installation/figures/cutouts/`) are generated
  A4 PDF/SVG files produced by `tools/make_cutouts.py`. Do not edit them by
  hand; edit the generator and re-run it.
- Downloadable files referenced by the docs are vendored under `docs/files/`
  instead of linking to ftp.openvario.org. Add new referenced downloads there;
  only link the FTP archive when no single file exists to vendor.

## Commit messages

Follow the XCSoar convention: `<scope>: <Imperative summary>` on one line,
no trailing period. The scope is a path or component (`docs/`,
`docs/installation:`, `site:`, `AGENTS.md:`). Use an optional prose body
explaining the reasoning; no bullet lists in the body, no trailers.

## Workflows

- `.github/workflows/site-ci.yml` runs the strict build on pull requests.
- `.github/workflows/deploy-site.yml` uploads the built site to
  `/documentation/` on the openvario.de server on pushes to `master`
  (Openvario repository only).
