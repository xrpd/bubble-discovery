# Bubble Discovery

An experimental discovery layer for Bubble Connector. Find researchers who can help with your current problems, and researchers whose problems you can help solve.

**[Try five examples in your browser](https://xrpd.github.io/bubble-discovery/)** · [Review the proposal](EVALUATION.md) · [Run a two-week pilot](PILOT.md)

A researcher studying search algorithms needs a counterexample on a small binary table. A voting theorist routinely enumerates binary tables. A directory organized by field might never introduce them.

What if a researcher could share **one request and one offer** before anyone subscribes to a feed? A reader could compare them locally and see why an introduction might help. People decide whether to make contact.

## Try it in five minutes

The [browser demo](https://xrpd.github.io/bubble-discovery/) includes two deliberate failures. Try **Different words** and **Wrong specialty**. The [offline copy](demo.html) works when downloaded and opened locally.

To reproduce the comparison, clone this repository and run the following commands from its root with Python 3.9+ and the standard library.

```sh
python3 -B match.py 2026-12-20 examples/search.json examples/voting.json examples/theory.json
python3 -B -m unittest -v
```

Expect one suggestion.

```text
search could ask voting [finite-search]
  Request: Can a greedy choice of the next test fail on a binary table of four rows and three columns?
  Offer:   We can enumerate small binary voter tables up to row and column permutations and return a witness.
```

The other search researcher offers a bibliography. Subject similarity alone does not trigger an introduction. The date is fixed to reproduce the experiment after the fictional profiles expire.

## Try it with a colleague

1. Copy [research.example.json](research.example.json) to a local file named `research.json`. Replace the fictional details, including the date. Leave listing off while drafting. An offer alone or a request alone is enough.
2. Choose a method tag and a sentence that describes the object, constraints and useful output. Compare your wording with a colleague’s. A short shared vocabulary can start with just one tag.
3. For a bilateral exchange, agree on the recipients, set listing to `direct` and send the file privately. Run `python3 -B match.py --include-direct YYYY-MM-DD first.json second.json` with the current UTC date and the two local paths. Keep the output within that audience.
4. For public discovery, review the entire file and choose `public` explicitly. A public feed owner can place it beside `feed.yaml`. Alternatively host just the profile separately and keep the research feed private. Never put confidential text in a public file.

Anyone can curate a starter list of links to consenting publishers. A reader can choose one or several lists. The suggested default bubble is a small optional starting list. There is no central registry to join, no automatic subscription and no collection of real profiles here.

## Review invitation

**Can you find a useful introduction we miss, or one we would regret making?** A pair of synthetic statements and an explanation are enough. [Reviewers](EVALUATION.md) can report privately to the person who asked or open a [public issue](https://github.com/xrpd/bubble-discovery/issues) using only fictional data. Agents should start with [AGENTS.md](AGENTS.md).

| Resource | Purpose |
|---|---|
| [Specification](SPECIFICATION.md) and [JSON Schema](research.schema.json) | Implement the optional profile independently |
| [Matcher](match.py) and [tests](test_match.py) | Reproduce the baseline and its limitations |
| [Pilot protocol](PILOT.md) | Test for useful introductions and measure the administration required |

## Origin and status

Draft 0.1, profile version 1. This is an independent proposal for [Bubble Connector](https://github.com/GunnarZarncke/bubble-connector-template), inspired by [Antonia Fichtbauer and Gunnar Zarncke’s LessWrong post](https://www.lesswrong.com/posts/7QCxReTkKiZNRs4xr/collaboration-in-ai-safety-research-ought-to-be-a-solved). The existing [public connectors page](https://bubble-connector.com/connectors) lists feeds. This experiment asks what would help a reader choose one. No upstream adoption or endorsement is implied.

## License

The original code, specification, documentation, demo and fictional examples in this repository are available under the [Apache License, Version 2.0](LICENSE). Authors choose the terms for their own profiles, feeds and research. Listing a profile does not license the underlying work.
