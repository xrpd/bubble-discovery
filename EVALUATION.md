# Can this suggestion be trusted?

The most useful review is a small example that changes a decision. A pair of statements with tags, a judgment about the introduction and a reason are enough. A longer evaluation can use the exercises below.

## Reproduce

Run the [two local commands](README.md#try-it-in-five-minutes). Read the request and offer. The matcher suggests asking Voting Lab about a binary table. Before doing so, check whether reordering columns preserves the greedy rule’s tie-breaking convention. This question is intentionally underspecified. A useful introduction can still require clarification.

## Challenge

| Change one thing | Baseline prediction | What to assess |
|---|---|---|
| Replace the offer tag with `enumeration` | The match disappears | Would a synonym list recover it without adding too many bad suggestions? |
| Keep the tag but offer only tree enumeration | The match survives | What object or method restriction would rule it out? |
| Change the provider to `direct` | Default run omits it | An authorized private run with `--include-direct` can see it |
| Set expiry to the comparison date | Both modes omit it | Neither side of a match may reactivate the other |
| Remove the file from a feed | The feed remains usable | A directory must avoid inferring consent from a missing file |

The first four cases exercise the local comparison. The fifth concerns directory practice. Try a different pair from your own field using fictional details. Define the intended outcome before running the comparison. Consider whether the same people would have found each other through subject labels alone.

## Report template

Copy only what helps. Use fictional text and omit real contact details, private paths and unpublished research.

```text
Revision and environment
Commands and observed output
Request and tag
Offer and tag
Expected decision and reason
Observed decision
Classification (implementation defect, specification ambiguity, matching limitation, or no issue)
Smallest proposed change and a case it could harm
Verdict (try unchanged, revise first, or abandon) and why
```

Return the report to whoever requested the review. If you choose to contribute publicly, a [GitHub issue](https://github.com/xrpd/bubble-discovery/issues) is enough. A patch is optional.
