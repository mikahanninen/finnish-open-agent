# Contributing

Two kinds of contributions are welcome: improving the **Finnish Open Agent** MCP server /
skill itself, and adding to the **directory** — open AI components plus Finnish skills, MCP
servers and tools.

## Listing a project in the directory

The directory on the site is generated from one file,
[`ecosystem/registry.yaml`](./ecosystem/registry.yaml). We **link to each project at its source
and never copy its code** — authors keep ownership, license, stars, and control. Listing is
free.

The quickest way to propose something is the
[suggestion form](https://github.com/mikahanninen/finnish-open-agent/issues/new?template=suggest-entry.yml).
If you'd rather do it yourself, it takes one small PR.

### Inclusion criteria

An entry belongs in one of two groups:

- **Finnish** (`scope: finnish`) — it helps with a Finnish service, dataset, or public/private
  system, or it is built for the Finnish language.
- **International** (`scope: global`) — an open component someone building an agent would
  reach for: a model, runtime, framework, MCP server, skill, or tool. Prefer the few that are
  widely used and maintained over a long list; a new category needs several entries worth
  keeping current.

Every entry also needs:

- **A public source** — a repo, model card, or package others can look at and use.
- **A clear license** — record it exactly as the source states it, including when it is not an
  open-source license (model licenses often aren't). Projects without any license are "all
  rights reserved"; we can still *link* to them, but please add a license so others know what
  they may do. (Consider MIT/Apache-2.0 for skills & MCPs.)
- **Signs of life** — archived or abandoned projects are left out, and removed when they get
  there.
- **Honest description** — say what it does and who it suits, in your own words. If it touches
  personal data or credentials (e.g. school, banking, health logins), note that plainly. Only
  claim Finnish-language support (`finnish_note`) that you can point to at the source.

Listing is not an endorsement, and we don't vet security — users verify projects themselves.

### How to add an entry

1. Fork and edit [`ecosystem/registry.yaml`](./ecosystem/registry.yaml): append an entry under
   its category.

   ```yaml
   - id: my-cool-thing            # unique, kebab-case
     name: My Cool Thing
     kinds: [mcp, skill]          # any of: mcp, skill, agent, library, framework, model, tool, spec
     author: your-handle
     repo: "https://github.com/you/my-cool-thing"   # or homepage: for a model card / project page
     license: MIT
     language: Python             # optional
     category: finnish-services   # one of the ids under `categories:` in the registry
     scope: finnish               # finnish | global
     domains: [transport]         # optional, Finnish entries: energy | weather | transport | registers | education | civic | other
     tags: [hsl, tickets]
     added: "2026-12-13"
     checked: "2026-12-13"        # the day you last verified the link, license and status
     description: >-
       One or two sentences on what it does and who it suits (English).
     description_fi: >-
       Sama kahdessa lauseessa suomeksi — the site shows the directory in both
       languages, so a Finnish description is required.
     # Optional, international entries only — Finnish support you verified at the source:
     # finnish_note: Finnish is in the model card's language list.
     # finnish_note_fi: Suomi on mallikortin kielilistalla.
   ```

2. Regenerate the catalog and the site's directory, and validate:

   ```bash
   uv run python scripts/render_catalog.py       # writes ecosystem/CATALOG.md
   uv run python scripts/render_directory.py     # writes docs/index.html, directory.json, sitemap.xml
   uv run python scripts/render_catalog.py --check       # CI runs both --check variants
   uv run python scripts/render_directory.py --check
   ```

3. Open a PR. We may tidy wording.

### Keeping entries current

Each entry carries a `checked` date. `scripts/check_links.py` runs monthly in GitHub Actions
and fails when a link is dead or a repository has been archived or renamed. When you review an
entry — link, license, still maintained — bump its `checked` date; when a project is archived
or abandoned, remove the entry.

## Contributing to the MCP server / skill

- Python, managed with `uv`. Set up: `uv venv && uv pip install -e ".[dev]"`.
- Add a service: base URL in `config.py`, a tool module under `src/finnish_open_agent/tools/`
  (Pydantic input + `@mcp.tool`, returning Markdown **or** JSON), register it in
  `tools/__init__.py`, and document the endpoint in the CLI skill.
- Keep it key-less where possible; gate anything needing a key behind an env var with an
  actionable error when it's missing.
- Tests: `uv run python -m pytest -m "not live"` (offline) and `-m live` (hits real APIs).
- Lint: `uv run ruff check src tests scripts`.

## Attribution & data licenses

The code here is MIT. The **data** each tool fetches is not — most Finnish open data is
CC BY 4.0 and requires crediting the originator (Fintraffic/Digitraffic, FMI, PRH, Statistics
Finland, avoindata.fi/DVV, Fingrid). Attribute accordingly in anything you publish.
