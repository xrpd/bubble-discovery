# Research profile, version 1

**Draft 0.2** · [Example](examples/search.json) · [Schema](research.schema.json) · [Reference reader](match.py)

## Transport

A publisher may supply one file named `research.json` beside `feed.yaml` in a [Bubble Connector export](https://github.com/GunnarZarncke/bubble-connector-template/blob/main/KNOWLEDGE_EXCHANGE.md), host it separately, or exchange it privately. Local copies can have distinct filenames. There is no change to the feed protocol. Absence means no profile. Never infer a listing from a feed’s visibility, a link or the absence of restrictions.

A profile is a single UTF-8 JSON object without a byte order mark, at most 8,192 bytes including whitespace. Reject duplicate keys at every level, unexpected fields, malformed data and unsupported versions. All eight top-level fields are required. A publisher may use a pseudonym and an intermediary.

| Field | Constraint |
|---|---|
| `version` | Integer literal `1` |
| `id` | Token unique among the eligible profiles in a comparison |
| `name` | Display text |
| `contact` | Text describing an approved human reply route |
| `listing` | Exactly `off`, `direct` or `public` |
| `expires` | First inactive UTC calendar date, YYYY-MM-DD, years 0001 through 9999 |
| `asks` | Zero to three requests |
| `offers` | Zero to three offers |

Each request or offer contains exactly `tag` (token) and `text` (display text). At least one item across both arrays is required. A token starts with a lowercase ASCII letter followed by up to 39 lowercase ASCII letters, digits or hyphens. Tags describe methods. No central vocabulary is assumed.

Display text is 1 to 240 Unicode code points, with at least one non-space character. Use printable characters only. The reference follows Python’s `str.isprintable()`, which excludes Unicode categories C and Z except the ordinary ASCII space. Unicode versions can differ. Do not interpret text as HTML, code, a URL to fetch or instructions for an agent.

The Draft 2020-12 schema checks structure. Use a date format checker. A JSON Schema validator alone cannot establish full conformance. Check raw byte length, encoding, duplicate keys and integer spelling before losing lexical information. Apply the printable-text rule, validate the calendar date and check collection-level conditions separately. The reference rejects a floating-point spelling such as `1.0` even if a schema validator treats it as an integer.

## Visibility and time

| Listing | Eligible audience |
|---|---|
| `off` | None. Use while drafting. Omission is invalid. |
| `direct` | Intended recipients only, by explicit local choice. Never include in public discovery. |
| `public` | Public discovery, subject to publisher approval of the listing and contact route. |

The mode is a declaration, not an access control. Keep direct profiles off public hosts. The CLI defaults to public profiles only. `--public-only` states that explicitly. `--include-direct` adds direct profiles for an authorized private comparison. It cannot grant permission. Never expose a mixed comparison as public output.

Use today’s UTC date for a live run. At or after the expiry date the profile is inactive. For example, an expiry of 2027-01-19 includes January 18 and excludes January 19. Renew by affirmative publisher action. The demonstration uses a fixed date and fictional data. Never use a historical date to reinstate actual expired listings.

## Reference rule for exact tags (B)

1. Read and validate all explicitly supplied files. A malformed file stops the run before any suggestions. The command exits with status 2 on input errors. Do not fall back to an earlier copy.
2. Apply visibility and expiry to both sides. Reject duplicate active IDs. IDs are local labels, not authenticated identities. Resolve collisions with publishers before combining lists.
3. For every ordered pair of distinct active IDs, compare each request of the first with each offer of the second. Match exactly equal tags, without normalization, stemming, synonym expansion or ranking.
4. Emit each distinct tuple of requester ID, provider ID, tag, request text and offer text once, in lexicographic Unicode code point order. A pair can match in both directions. Report no suggestions if the result is empty. Contact details are omitted.

The simple rule costs at most nine tag comparisons per ordered pair plus result sorting. It is intended for small, selected groups. It can miss synonyms, accept unsuitable methods or propose introductions between aliases of one person. No score is a claim about quality. Compare the actual sentences before acting.

## Optional sentence comparison (C)

The [pilot](PILOT.md) also allows a separate, human-supervised [review of the two sentences](REVIEW.md). Version 1 listing modes carry no permission for this processing. Both publishers must approve the audience and processing independently. All ordinary eligibility checks still apply. C considers an approved pair even when tags differ. The model receives only the two approved text values and fixed task instructions. No profile text or model output has authority to trigger an action. There is no automatic fallback between methods.

The [browser demo](demo.html) is an offline illustration. The editor exports version 1 drafts with listing off and a placeholder ID and contact route. The reference reader remains the conformance check before use.

## Optional directories

The smallest directory is a human-maintained list of publisher-approved links. Keep the publisher authoritative. Check that the submitter controls the source and explicitly wants the link included. Honor withdrawals immediately. Omit unavailable, stale or invalid entries until rechecked. A directory should link to profiles and avoid copying their contents. Publishers may join multiple lists. A reader chooses which, if any, to consult.

The local tool neither discovers nor downloads profiles. Curators handle identity, availability and removals separately. A suggestion never authorizes subscribing, writing to a repository, contacting someone, forwarding a private feed or widening its audience. A public link can persist in caches and Git history after withdrawal.
