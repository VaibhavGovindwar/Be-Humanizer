<p align="center">
  <img src="assets/hero.svg" alt="Be-Humanizer — Detect AI patterns. Refine the writing. Preserve the meaning." width="100%">
</p>

<h1 align="center">Be-Humanizer</h1>
<p align="center"><em>Detect AI patterns. Refine the writing. Preserve the meaning.</em></p>

<p align="center">
  <a href="#installation"><img alt="skill" src="https://img.shields.io/badge/claude-skill-38bdf8"></a>
  <a href="#license"><img alt="license" src="https://img.shields.io/badge/license-MIT-a78bfa"></a>
  <a href="#"><img alt="status" src="https://img.shields.io/badge/status-active-22c55e"></a>
</p>

---

## What it is

**Be-Humanizer** is a Claude skill that catches and rewrites AI-sounding prose. It's built on two sources kept consistent with each other:

1. **[Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)** — WikiProject AI Cleanup's descriptive catalog of tells found in real AI-generated Wikipedia edits.
2. **A human-first writing protocol** — the same patterns turned into prescriptive rules, plus genre-specific tone guidance and a pre-send checklist.

Full details on installing and running it — in Claude Code's terminal, on claude.ai, and compatible agents — are in **[INSTALL.md](INSTALL.md)**. See [COMPATIBILITY.md](COMPATIBILITY.md) for native support versus instruction-based workarounds, and [tests/](tests/) for balanced evaluation cases.

## Repository layout

```
be-humanizer/
├── .claude-plugin/
│   ├── plugin.json           # plugin manifest (for Claude Code plugin installs)
│   └── marketplace.json      # makes this repo installable as a marketplace
├── skills/
│   └── be-humanizer/
│       ├── SKILL.md          # the skill itself — rules + trigger conditions
│       └── references/
│           └── wikipedia_patterns.md   # full sourced word lists, examples, caveats
├── assets/
│   ├── hero.svg               # README banner
│   └── thumbnail.svg          # repo social-preview image
├── README.md
└── INSTALL.md                 # step-by-step install + public-listing guide
```

## Quick start

```
/plugin marketplace add https://github.com/VaibhavGovindwar/Be-Humanizer
/plugin install be-humanizer@be-humanizer-marketplace
```

See [INSTALL.md](INSTALL.md) for installation, validation, ZIP packaging, and behavioral testing. See [COMPATIBILITY.md](COMPATIBILITY.md) for platform-specific support notes.

## Usage

```
/be-humanizer
```

Or just write normally — once installed, Be-Humanizer's rules apply automatically to substantial written output unless you've asked for a different style.

## What it catches

| Category | Examples |
|---|---|
| AI vocabulary | delve, tapestry, boasts, underscore, pivotal, crucial, meticulous, testament, vibrant, fostering, showcase, align with, enhance |
| Inflated significance | "stands as a testament to," "plays a pivotal role," "marks a significant moment" |
| Structural tics | negative parallelisms ("not just X, but Y"), forced rule-of-three, present-participle tack-on clauses |
| Formatting tells | Title Case headings, mechanical bolding, bullet-ized prose, unnecessary tables, stray Markdown in the wrong context |
| Chatbot residue | "Certainly!", "I hope this helps," knowledge-cutoff disclaimers, unfilled placeholders |
| Content integrity | vague attribution ("experts say"), fabricated citations, blurred fact vs. interpretation |

Full lists and sourcing are in [`skills/be-humanizer/references/wikipedia_patterns.md`](skills/be-humanizer/references/wikipedia_patterns.md).

## Philosophy

No single tell is proof. An em dash or one "crucial" means nothing on its own — these patterns are signal in clusters, not in isolation. Be-Humanizer treats its own catalog the same way: a checklist for catching structural habits, not a list of banned words to dodge mechanically.

## Testing

Run the fixture integrity tests with:

```bash
python -m unittest discover -s tests -v
python scripts/package_skill.py
```

These tests validate the skill assets and evaluation fixtures. They do not score model outputs; use the scenarios in `tests/cases.json` for manual or model-assisted review.

## Contributing

Issues and pull requests are welcome — especially additions to the pattern list as new model generations introduce new tics, or corrections where a flagged pattern turns out to be common in ordinary human writing too.

## License

MIT
