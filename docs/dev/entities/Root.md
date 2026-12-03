---
types: [Dataset]
root: true
---

# Root data entity

The root data entity of an RO-Crate that follows this profile: the dataset
the crate describes.

The crate describes creating a shopping list and mentions a separate action
of watching a TV programme. The two actions are not required to overlap in
time by the machine-actionable rules.

## Properties

| Property      | Level | Count | Value        | Description                                        |
|---------------|-------|-------|--------------|----------------------------------------------------|
| `name`        | MUST  | 1     | text         | A short name for the dataset.                      |
| `description` | MUST  | 1     | text         | What the dataset is, for someone who finds it.     |
| `license`     | MUST  | 1..*  |              | The licence of the dataset, as a URL or an entity. |
| `conformsTo`  | MUST  | 1..*  | this profile | This profile's IRI, among any others.              |
| `about`       | MUST  | 1..*  | [List creation](CreateAction.md) | An action creating a shopping list. |
| `mentions`    | MUST  | 1..*  | [TV watching](WatchAction.md) | An action watching a TV programme. |
| `hasPart`     | MUST  | 1..*  | [Shopping list](ShoppingList.md) | A shopping list in the crate. |
