---
# The profile's metadata, from which the Profile Crate is generated
profile:
  name: "Hello"
  description: "An RO-Crate profile for shopping lists made while watching TV programmes."
  license: {id: "http://spdx.org/licenses/Apache-2.0", name: Apache License 2.0}
  authors:
    - {name: "Joe Bloggs", id: "https://orcid.org/0000-0002-1825-0097"}
date: 2026-12-03
version: dev
status: draft
permalink: https://stain.github.io/ro-crate-test-2/dev
signposting:
  - {rel: describedby, href: profile/ro-crate-metadata.json, type: application/ld+json, profile: 'https://w3id.org/ro/crate'}
  - {rel: cite-as, href: 'https://stain.github.io/ro-crate-test-2/dev'}
  - {rel: license, href: 'http://spdx.org/licenses/Apache-2.0'}
  - {rel: type, href: 'https://schema.org/CreativeWork'}
  - {rel: type, href: 'https://schema.org/AboutPage'}
---

# Hello

## Overview

Hello is a draft RO-Crate profile for shopping lists made while watching TV
programmes, such as Traitor. The [root data entity](entities/Root.md) links
a [list creation action](entities/CreateAction.md), its
[shopping list](entities/ShoppingList.md), and a
[watching action](entities/WatchAction.md) whose object is a
[TV series](entities/TVSeries.md) or [episode](entities/TVEpisode.md).

The actions are separate schema.org `CreateAction` and `WatchAction`
entities. This draft does not require timestamps or validate that the
actions overlap. Authors should include the list created by the action in
the root dataset's `hasPart`; the machine-actionable rules do not compare
the two references.

The generated SHACL applies the specified types to every value of the
root's `about`, `mentions` and `hasPart`, every list creation `result`, and
every watching action `object`, not just to one qualifying value.

## Requirements

Each kind of entity's requirements are listed below. The same
machine-actionable rules are in the
[Profile Crate](profile/ro-crate-metadata.json). See also the
[terms](../terms/index.md) and the
[hello-world example](examples/hello-world/ro-crate-metadata.json).

<!-- entities -->

Joe Bloggs is the profile author. The supplied ORCID
`0000-0002-1825-0097` is an intentional example identifier.
TODO: replace or remove this example ORCID before the first release.
