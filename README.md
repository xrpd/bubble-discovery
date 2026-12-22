# Bubble Discovery

A researcher needs a counterexample on a small binary table. A voting theorist knows how to enumerate tables like these. How would they find each other if one calls the method finite search and the other calls it enumeration?

**[Explore the fictional directory](https://xrpd.github.io/bubble-discovery/)** · [How it works](https://xrpd.github.io/bubble-discovery/#about) · [Try a match](https://xrpd.github.io/bubble-discovery/#compare/words) · [Draft a profile](https://xrpd.github.io/bubble-discovery/#draft)

Bubble Discovery is an independent experiment for [Bubble Connector](https://github.com/GunnarZarncke/bubble-connector-template). A short, optional profile lets a group share a question, an offer of help, or both. A reader can explore a possible collaboration before subscribing to a feed. People decide whether to make contact.

## What’s new in 0.2

- A searchable directory of nine fictional groups, eight interactive comparisons and a short [introduction](https://xrpd.github.io/bubble-discovery/#about). The [single HTML file](demo.html) also works offline.
- A local editor can create a downloadable version 1 profile with listing turned off. No entries are submitted or stored by this site. The [profile format](SPECIFICATION.md) remains compatible with 0.1.
- A [two-week pilot](PILOT.md) compares directory choices, exact method tags and optional [sentence review](REVIEW.md). The browser shows illustrative judgments written in advance. A separate local helper prepares approved pairs and validates advisory replies. There is no live model or automatic introduction on the site.

## An example to explore

In [Different words](https://xrpd.github.io/bubble-discovery/#compare/words), the groups might work together even though the tags differ. In [Wrong specialty](https://xrpd.github.io/bubble-discovery/#compare/specialty), the tags agree but the method only covers trees. You can compare your own view with each approach. A [withdrawn offer](https://xrpd.github.io/bubble-discovery/#compare/withdrawn) leaves both comparisons.

Independent curators could maintain optional starter lists of links to consenting publishers. Readers could choose one list or several. There is no central registry, automatic subscription or collection of real profiles here.

## Sharing a profile

The [editor](https://xrpd.github.io/bubble-discovery/#draft) or [template](research.example.json) gives you a starting point. A useful statement often describes an object, a constraint and a result you could use. Before sharing, you can choose a distinct ID, a human contact route, an expiry date and an audience.

- **Off** keeps the entry out of comparisons. A file on a public host can still be read.
- **Direct** is for an agreed private audience. Two people can exchange files privately and compare them locally with `python3 -B match.py --include-direct YYYY-MM-DD first.json second.json`, using the current UTC date. Results stay within the approved audience.
- **Public** is for material you are comfortable publishing. An approved profile can live beside `feed.yaml` or separately from the feed. Model processing in this pilot requires separate permission in every case.

## Reproducing the tag comparison

With Python 3.9+ and the standard library, you can run this fixed-date example from the repository root. The fixture represents the **Shared method** variation.

```sh
python3 -B match.py 2026-12-20 examples/search.json examples/voting.json examples/theory.json
python3 -B -m unittest -v
```

The one suggestion is `search could ask voting [finite-search]`. The other search researcher offers a bibliography. The date lets the fictional example work after the fixtures expire. Live comparisons use the current UTC date.

[Review exercises](EVALUATION.md) include suggested checks for the directory, model boundary and examples. A short description of a missed introduction or a doubtful suggestion is welcome via a [public issue](https://github.com/xrpd/bubble-discovery/issues) with fictional data only. Agent reviewers can start with [AGENTS.md](AGENTS.md).

## Origin and status

Draft 0.2, profile version 1. This is an independent proposal for [Bubble Connector](https://github.com/GunnarZarncke/bubble-connector-template), inspired by [Antonia Fichtbauer and Gunnar Zarncke’s LessWrong post](https://www.lesswrong.com/posts/7QCxReTkKiZNRs4xr/collaboration-in-ai-safety-research-ought-to-be-a-solved). The existing [public connectors page](https://bubble-connector.com/connectors) lists feeds. This experiment asks what would help a reader choose one. No upstream adoption or endorsement is implied.

## License

The original code, specification, documentation, demo and fictional examples in this repository are available under the [Apache License, Version 2.0](LICENSE). Authors choose the terms for their own profiles, feeds and research. Listing a profile does not license the underlying work.
