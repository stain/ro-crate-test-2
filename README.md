# Hello

Hello is a draft RO-Crate profile for shopping lists made while watching TV
programmes, such as Traitor. Its draft requirements cover a shopping list,
its creation and a separate action of watching a TV series or episode.

- Home page: <https://stain.github.io/ro-crate-test-2/>, listing versions and
  terms (published from `docs/` on GitHub Pages)
- Development version: [`docs/dev/`](docs/dev/index.md), with its entity
  requirements in [`docs/dev/entities/`](docs/dev/entities/) and the generated
  [Profile Crate](docs/dev/profile/ro-crate-metadata.json)
- Terms: [`docs/terms/`](docs/terms/ro-crate-metadata.json)
- Author: Joe Bloggs (the supplied ORCID
  [`0000-0002-1825-0097`](https://orcid.org/0000-0002-1825-0097) is an
  intentional example identifier)

TODO: replace the temporary GitHub Pages namespace with a w3id namespace
before the first release.

TODO: replace or remove the example ORCID before the first release.

## Using the profile

An RO-Crate follows this profile by listing the IRI of one of its released
versions in the `conformsTo` of its root dataset, and meeting that version's
requirements. Check a crate with the validators described in the
specification.

## Contributing

[DEVELOPMENT.md](DEVELOPMENT.md) explains how to build and check the
profile, work with coding agents, publish it and release a version. Coding
agents start with [AGENTS.md](AGENTS.md).

## Licence

The specification, Profile Crate, terms and examples are licensed under the
[Apache License 2.0](LICENSE).

This repository was made from the
[RO-Crate MASP profile template](https://github.com/stain/ro-crate-masp-profile-template)
(CC0 1.0). These files keep the licences of their sources (see
[NOTICE](NOTICE)):

- `scripts/masp_to_shacl.py` and the agent skills in `.agents/skills/`,
  copied from [ro-crate-skills](https://github.com/stain/ro-crate-skills):
  [Apache License 2.0](LICENSES/Apache-2.0.txt).
- `scripts/fix_xlsx_sync.py` and `docs/stylesheets/extra.css`, copied from
  [Five Safes RO-Crate](https://github.com/eScienceLab/Five-Safes-RO-Crate):
  [MIT License](LICENSES/MIT.txt).
