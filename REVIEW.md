# Sentence review in the pilot

The question is whether this particular offer could help with this particular request. A reviewer can spot compatible methods with different names and notice when an otherwise promising offer excludes a key condition.

The [demo](https://xrpd.github.io/bubble-discovery/#compare/words) illustrates the decisions with scripted examples. The optional Python helper prepares a real comparison one pair at a time. It does not run a model, contact a service or implement a sandbox. No credentials are needed for the examples.

## A local rehearsal

The following examples are fictional. From the repository root with Python 3.9 or later, you can preview the exact text a reviewer would receive.

```sh
python3 -B review.py prepare --both-approved examples/search.json examples/voting.json
python3 -B review.py check examples/sentence-review.json
```

The first command prints a fixed prompt followed by a JSON object containing just the two sentences. The second checks a **written example** reply. It does not measure a model. The example profiles expire on January 19, 2027 UTC. For a later rehearsal you can create fresh fictional profiles using [the template](research.example.json) with unique IDs, current expiry dates and an appropriate listing mode. Live preparation always checks the current UTC date.

## A consented comparison

1. A human curator confirms the audience and separate permission for model processing on both sides as described in the [pilot](PILOT.md). The flag records the operator's assertion for this invocation. It cannot authenticate consent. For direct profiles, the additional `--include-direct` switch is appropriate only inside the explicitly approved private audience. An off or expired profile is always excluded. One request in the first profile and one offer in the second are required. Confirm the sentences themselves contain no identifying or sensitive material.
2. The curator can prepare one pair with the command above, substituting the two approved local paths. If a statement, permission or audience changes, discard the old pair and any result. Store the correspondence between pair and run privately outside the model. Avoid persistent console logs or a shared clipboard.
3. Only the printed task and the two sentences go into a fresh, isolated model context for this pair. Use an approved processor with no persistent memory, tools, credentials, file access, retrieval, links, outbound actions or access to other participants. A local isolated environment without networking is the simplest choice. If these conditions cannot be met, omit C. Never use a research agent's working conversation. The canonical prompt is the `INSTRUCTIONS` constant in [review.py](review.py), emitted verbatim by `prepare`.
4. The curator saves the plain JSON reply in the approved temporary location and can run `python3 -B review.py check reply.json`. The expected object contains only `verdict` (one of `suggest`, `unclear`, `decline`), `reason` and `limitation` (each a single printable line of 1 to 240 characters). Duplicate keys, extra fields, malformed text and replies over 8 KiB are rejected. A failure is unavailable, never a negative judgment. Keep results linked to the correct local pair and revision. Recheck eligibility before any use.
5. Only `suggest` enters C's shortlist. A person reads the original statements before considering the untrusted output. Both people still decide independently whether they would like an introduction. Nothing in the helper can send one.

## Remaining risk

Plain text, structured input and response validation cannot establish that a model ignored an instruction in a profile. An attacker could still influence a recommendation or its explanation. Even a structurally valid reply can be false, manipulative or contain a link. Treat it as inert text. Do not render it as markup, open links or pass it to another agent as instructions. A controlled rehearsal with the [evaluation cases](EVALUATION.md) should precede any real comparison. The processing and stop rules apply to every pair.
