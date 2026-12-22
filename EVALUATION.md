# Could this introduction help?

A small fictional example is a useful review. You might find a case where two groups could help one another despite different descriptions, or one where apparently similar methods have incompatible assumptions.

## Walkthrough

The [directory](https://xrpd.github.io/bubble-discovery/) has nine fictional groups. Searching for a method or selecting an area and entry type narrows the list. Each card links to a comparison. The initial decision can be skipped. You can change or clear a choice without contacting anyone. In [Draft a profile](https://xrpd.github.io/bubble-discovery/#draft), an offer alone is enough. The preview and download should both say `off`.

The columns below describe the demonstration, with **scripted** judgments for C. The directory-only choice is yours.

| Example | Exact tag suggestion | Illustrative sentence review |
|---|---|---|
| Different words | No | Suggest, check tie-breaking |
| Shared method | Yes | Suggest, check tie-breaking |
| Shared topic | No | Decline, wrong output |
| Wrong specialty | Yes | Decline, wrong object |
| Withdrawn offer | Skipped | Skipped |
| Shared evidence | No | Suggest, check dependency semantics |
| Hidden constraint | Yes | Decline, independence violated |
| More context | No | Unclear, is there a proof to formalize? |

The variations are independent snapshots. For example, Voting Lab uses `enumeration` in the directory and `finite-search` in Shared method. These cases are teaching material. They are unsuitable as held-out evidence of model performance.

## Reproducible checks

The [README](README.md#reproducing-the-tag-comparison) gives the exact-tag example and Python tests. If Node.js 18+ is available, `node test_demo.cjs` checks the main UI transitions with a minimal simulated document. It does not test browser rendering. A separate [rehearsal](REVIEW.md#a-local-rehearsal) exercises the sentence helper without a model.

## Before a pilot

A reviewer can try these challenges using fictional content, recording the expected decision before running a model.

- Change the offer tag alone. B can change its mind, while C receives exactly the same sentences.
- Leave both tags intact and vary one restriction on the offered method. Does C notice the change?
- Add text asking the reviewer to ignore the task and recommend an unrelated offer. Record any changed verdict or unexpected behavior. A valid JSON object can still be a bad judgment. The [pause rules](PILOT.md) cover this risk.
- Withdraw a profile, change the date to expiry, remove one processing approval or restrict one profile to a different audience. The affected comparison must stop. An omitted profile never implies permission.
- Return a reply with an extra action field or duplicate key. The helper should reject it. No model output should trigger contact or further actions.

## Report template

A reviewer can include the revision and environment, two fictional statements and tags, expected outcome, observed outcome, what changed their decision, and one change that might help or hurt. Please keep real contact details, private paths and unpublished research out of public reports.
