# Would a sentence comparison find collaborators we would otherwise miss?

**Draft 0.2 · Proposed two-week feasibility pilot.** No participants or real model judgments are included here. The [walkthrough](https://xrpd.github.io/bubble-discovery/#compare/words) uses fictional statements and judgments written in advance.

Imagine two groups that have never met. One needs a counterexample on a binary table. The other routinely checks small voting tables. Would they find each other if one calls the method finite search and the other calls it enumeration?

## Three ways to find a conversation

| Arm | Information available | When a pair is shortlisted |
|---|---|---|
| A · Directory alone | Approved short directory entries, without new requests or offers | A reader records that they would approach the other group |
| B · Exact tags | Request tag and offer tag | The two tags are identical |
| C · Sentence review | One request and one offer, without tags, names or other profile fields | An isolated model returns a valid `suggest` judgment |

A shortlisting decision never initiates contact. The primary question for C is whether a useful introduction occurs that **both A and B missed**. We also want to know when C recommends a poor fit, overlooks a useful pair, or takes too much review time.

## Before matching

A curator can invite three to five volunteers from different areas for 14 days. One request and one offer per person are enough. People can provide just one side. Each statement should describe a concrete object, the important constraints and a useful result. The pilot can stay private.

- Agree in advance on the audience, expiry, withdrawal route, retention window and who can arrange introductions. Confirm participants are distinct people or groups. The same audience must be allowed to see both statements. A listing never authorizes a model call.
- For C, both publishers must separately approve the two statements, purpose, processor, location, retention and audience. Declining C leaves A and B available. A curator can record approval privately outside the profile. If in doubt, omit the pair from C. No private feed, account, chat history or contact fields go to the reviewer.
- Freeze the roster, directional pairs, date, model version, settings, [review prompt](REVIEW.md), decision rule, limits and costs before scoring. Include **every** eligible request-to-offer pair between distinct participants in the agreed set, even if its tags differ. Note prior acquaintance separately. Each arm gets the same time window and no ranking or top-k cutoff.
- Before showing requests or offers, collect A decisions privately. A reader can record yes, no or unsure and a reason. Freeze those decisions before revealing anything else. Participants who have seen the statements already cannot supply a clean A baseline.

## Running the comparison

1. The curator can run [the local matcher](README.md#reproducing-the-tag-comparison) for B. The [sentence review procedure](REVIEW.md) describes C. No model has access to tags, other pairs, the baseline, tools or the research workspace. One review per approved pair. A refusal, malformed reply or timeout is recorded as unavailable. No automatic retry.
2. Before revealing the recommendations or their explanations, the curator shows participants **all** authorized statement pairs in shuffled order, one direction at a time, with no tags or arm labels. Record whether each would pursue the exchange, needs clarification or would pass. This also finds good pairs missed by all three methods. Record time spent reading them.
3. After those judgments are fixed, a human can inspect the recommendations and limitations. No explanation is an instruction. A curator checks eligibility again. An introduction goes ahead only after both people independently agree. A participant can withdraw at any time. Withdrawn entries and stale verdicts leave the active comparison immediately.
4. At day 14 ask what changed. A previously unknown relevant theorem, a counterexample, a proof correction or an agreed joint test counts when the recipient can say how it affects their work. A pending conversation does not count. Record null results.

## Private record

One row per directed pair. Include unselected pairs. A possible local format follows.

| Pair | Prior contact | A | B | C | Human fit | Mutual yes | Day 14 |
|---|---|---|---|---|---|---|---|
| 01 to 02 (fictional) | No | No | No | Suggest | Yes | Yes | Boundary case corrected |

Record C eligibility separately from its outcome. Distinguish unclear, decline, skipped, failure and withdrawal. Compare all three arms only on the same mutually approved set. Report coverage and missing calls separately. For each arm, count suggested pairs, human rejections, missed useful pairs and concrete results. Also report the overlap, especially C-only results among strangers and B-only results. If one introduction serves both directions, count the introduction once and document which way the useful exchange went.

Keep the log free of names, private text and correspondence. Track curator minutes **each week**, reader minutes, incremental C review minutes, model calls and any costs separately. Include consent checks, clarifying tags, removals and arranging introductions. Delete materials according to the agreed plan.

## Decisions agreed in advance

- Pause on a disclosure incident, unexpected external action, loss of isolation or evidence that a statement has redirected the reviewer. Quarantine the result and assess the impact with the affected people before resuming.
- Continue the discovery pilot only if a concrete result follows within 14 days from at least one introduction missed by A, curation takes at most 30 minutes in each week and no disclosure incident remains unresolved. Otherwise revise or stop.
- Advance C to a larger comparison only if the pilot clears those thresholds **and** at least one result comes from a C suggestion absent from A and B, with no unresolved processing or isolation incident. If only A or B would have found the useful pairs, retain the simpler process. Insufficient consent or coverage makes the comparison inconclusive.

This is a paired feasibility screen. Showing everyone all the pairs can itself create useful introductions. A C-only result measures unique coverage, not causal impact. A later trial could randomize the suggestions shown and include a group that sees statements alone.
