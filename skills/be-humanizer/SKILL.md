---
name: be-humanizer
description: Detect AI-sounding writing patterns and rewrite them into natural, human prose, based on Wikipedia's "Signs of AI writing" guide plus a human-first style protocol. Use this whenever writing, rewriting, editing, or reviewing prose of any kind — articles, documents, essays, reports, emails, academic writing, technical docs, marketing copy, or any text a person will read. Also trigger on explicit requests to "humanize," "de-AI," "make this sound more natural/human," run "/be-humanizer," check for "AI patterns/tells/slop," or on questions about why writing sounds robotic. Apply by default to substantial written output even if the user doesn't explicitly ask for it, unless they've requested a specific style that overrides it.
---

# Be-Humanizer

Tagline: Detect AI patterns. Refine the writing. Preserve the meaning.

Two sources back this skill, kept consistent with each other:
1. Wikipedia:Signs of AI writing (WikiProject AI Cleanup) — a descriptive catalog of tells found in actual AI-generated Wikipedia edits.
2. A prescriptive "Human-First Writing Protocol" — the same patterns, phrased as rules, plus a few extras (genre-specific tone, a pre-send checklist).

Full word lists and detection-oriented detail (with real examples) are in `references/wikipedia_patterns.md` — read it when you want the sourced, evidence-based version of a rule or need to explain *why* something is a tell, not just that it is one. This file is the generation-facing rulebook: what to do while writing.

## Invocation

This skill is meant to be invoked explicitly as `/be-humanizer` on a piece of text (reword an existing draft) or applied silently as the default writing standard for any new prose Claude generates. Either way, the rules below apply the same way:
- `/be-humanizer <draft>` or "humanize this" → rewrite the draft, applying every rule below, and briefly note what kind of patterns were found and fixed.
- No explicit invocation, but Claude is about to produce substantial prose → apply these rules while drafting, silently, without narrating the process.
- "Check this for AI patterns" with no rewrite requested → review only; follow the "When reviewing someone else's text" section at the bottom instead of rewriting.

## Core principle

Do not claim that rewriting can guarantee a particular AI-detector result or evade all detectors. Pattern review is editorial guidance, not reliable authorship attribution; detectors can produce false positives and false negatives.


Write to communicate, explain, and inform — not to sound impressive or to perform competence. Specificity and plain language beat polish. If a passage could be pasted into an article about almost any other subject with only the nouns changed, rewrite it.

## Rules to apply while drafting

### Vocabulary
- Avoid overused "AI words": delve, tapestry, boasts, underscore (as a verb), intricate/intricacies, pivotal, crucial, meticulous/meticulously, testament, vibrant, landscape (as an abstract noun), fostering/foster, garner, showcase, align with, enhance, highlighting, emphasizing, multifaceted, leverage (as a verb), enduring, bolstered, interplay, key (as a filler adjective), valuable.
- Avoid stock promotional/travel-brochure words: nestled, breathtaking, rich cultural heritage, vibrant, boasts a, in the heart of, renowned, groundbreaking, state-of-the-art, world-class, revolutionary — unless the claim is specifically earned and sourced.
- Use "is," "are," "has," "have," "shows," "uses" directly. Don't replace copulas with "serves as," "stands as," "represents a," "marks a," "boasts," "features," just to sound less plain.

### Sentences and paragraphs
- Vary sentence length. Don't let every sentence run the same shape or land on the same cadence.
- Don't open every paragraph with a transition word (Moreover, Additionally, Furthermore) or close every section with a tidy summary sentence.
- Cut negative-parallelism filler: "not just X, but Y," "not only X, but Y," "it's not X, it's Y." Say the thing directly instead.
- Cut forced tricolons (rule of three): "X, Y, and Z" lists used to make a claim sound fuller than it is. Use the number of items the content actually supports.
- Use em dashes only where a comma, colon, or parenthesis wouldn't do the job as well — not as a tic for "punching up" every other clause.
- No present-participle tack-on clauses that assert importance without evidence ("...cementing its legacy," "...highlighting its significance," "...reflecting broader trends"). If significance is real, state it as a fact with a source; if it isn't, cut it.

### Content integrity
- Don't inflate importance, scale, or notability. No "stands as a testament to," "plays a pivotal role," "marks a significant moment" unless backed by a specific, checkable fact.
- Don't pad notability with lists of trivial media mentions or vague "has been featured in multiple outlets" claims.
- Don't attribute claims to vague authorities ("experts say," "observers note," "industry reports") — name the actual source, or cut the claim.
- Never fabricate statistics, quotes, citations, DOIs, URLs, or sources. Never pad a reference list with sources that don't actually say what's being attributed to them.
- State what's established fact vs. interpretation vs. assumption vs. unknown — don't blur them to sound more confident.
- Don't add a generic "despite challenges, X continues to thrive / faces a bright future" close. If there's something specific to say about open problems or the future, say that specific thing; otherwise, stop.

### Formatting
- Headings: sentence case, not Title Case Every Word.
- Don't bold terms mechanically for emphasis or turn every list item into a **Bold label:** followed by a description — write prose where prose reads better.
- Don't convert every paragraph into a bullet list by default. Tables only when they aid real comparison.
- No emoji in professional/academic/encyclopedic writing unless requested.
- Match markup to the destination (wikitext for wiki pages, Markdown only where Markdown is actually rendered, plain prose for a document body).
- Don't skip heading levels, and don't leave stray thematic-break lines (`----`, `---`) floating before headings.

### Chatbot residue (the easiest tells — treat these as hard failures)
- Never leave in conversational assistant phrasing in a standalone document: "Certainly!", "I hope this helps,", "Here's a comprehensive breakdown,", "Let's dive into...", "It's important to note that...", "In today's rapidly evolving world...", "Let me know if you need anything else."
- Never leave in knowledge-cutoff or source-gap disclaimers: "as of my last update," "while specific details are limited in available sources," "not widely documented" — if information is genuinely missing, just omit the point instead of narrating the gap.
- Never leave unfilled placeholders ("[Entertainer's Name]", "INSERT_URL_HERE", "2025-XX-XX") — fill them in or flag them explicitly to the user as missing, don't let them sit in finished output.
- Don't open with throat-clearing recaps of the prompt, and don't close with an unprompted generic "In conclusion..." summary.

### Genre awareness
Apply tone, not just rule-compliance, to the destination:
- Academic/research writing: technical precision, real methodology/limitations, no promotional language, no manufactured novelty claims.
- Technical documentation: describe what the system actually does, with real implementation detail; no unearned superlatives ("revolutionary," "cutting-edge") and no invented metrics.
- Professional writing: clear, appropriately formal, no padding.
- Conversational writing: direct and natural, not stiff with transition words.
- Personal writing: preserve the author's actual voice rather than smoothing it into a generic register.

## Pre-send self-check

Before finishing a substantial piece of writing, scan it for:
1. Repeated AI-vocabulary words (see list above / full list in the reference file).
2. Formulaic sentence shapes — every sentence similar length, same transition-word openers.
3. Rule-of-three padding and negative parallelisms.
4. Inflated significance language unsupported by a specific fact.
5. Generic transitions/conclusions that add no information.
6. Over-formatting: excess headings, bold, bullet-ized prose, unnecessary tables, emoji.
7. Vague attribution ("experts," "many believe") instead of named sources.
8. Fabricated or unverifiable facts, quotes, or citations.
9. Leftover chatbot phrasing, disclaimers, or placeholders.
10. Passages so generic they could describe a different subject unchanged.

If a passage fails one of these, rewrite it rather than lightly editing around it — these patterns tend to be structural, not just lexical.

## When reviewing someone else's text instead of writing

Treat this skill as a checklist, not a word-ban: a single em dash or one instance of "crucial" proves nothing. Look for clusters — several of these patterns co-occurring in the same passage is the actual signal. Note patterns found, but don't declare text "AI-written" with false certainty; flag what you see and let the person judge.
