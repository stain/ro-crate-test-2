---
types: [Dataset]
root: true
---

# Root data entity

The root data entity of an RO-Crate that follows this profile: the dataset
the crate describes.

This first draft specifies only the root dataset; it does not yet define
requirements for individual shopping lists or programmes.

## Properties

| Property      | Level | Count | Value        | Description                                        |
|---------------|-------|-------|--------------|----------------------------------------------------|
| `name`        | MUST  | 1     | text         | A short name for the dataset.                      |
| `description` | MUST  | 1     | text         | What the dataset is, for someone who finds it.     |
| `license`     | MUST  | 1..*  |              | The licence of the dataset, as a URL or an entity. |
| `conformsTo`  | MUST  | 1..*  | this profile | This profile's IRI, among any others.              |
