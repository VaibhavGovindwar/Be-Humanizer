# Wikipedia:Signs of AI writing — full pattern reference

Source: en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing (WikiProject AI Cleanup advice page; not a formal policy). This is the descriptive, evidence-based version behind the rules in SKILL.md — consult it for the reasoning, the exact word lists, and real examples.

Caveat from the page itself: this is not a ban on words or punctuation. Not all text with these features is AI-generated, since LLMs are trained on human writing. Signs are evidence of a *potential* problem, not the problem itself, and are most useful in combination — one em dash or one "pivotal" proves nothing.

## Content

- **Undue emphasis on significance/legacy/broader trends** — words to watch: stands/serves as, is a testament/reminder, a vital/significant/crucial/pivotal/key role/moment, underscores/highlights its importance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted. Applied even to mundane subjects (etymology, population counts, a species with no real conservation data).
- **Undue emphasis on notability/attribution/media coverage** — words to watch: independent coverage, local/regional/national/[country] media outlets, profiled in, written by a leading expert, active social media presence. Includes whole "Media coverage" list-sections built just to assert notability.
- **Superficial analyses** — a present-participle ("-ing") clause tacked onto a sentence end, often with vague attribution: highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., cultivating/fostering..., encompassing..., valuable insights, align/resonate with. Usually unattributed synthesis/opinion by Wikipedia standards.
- **Promotional/advertisement-like language** — boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array.
- **Vague attributions / weasel wording** — industry reports, observers have cited, experts argue, some critics argue, several sources/publications (when only one or two are actually cited), "such as" before a list implied to be non-exhaustive when sources don't support that.
- **Outline-like "Challenges and Future Prospects"** — "Despite its [positive], X faces challenges..." ending in vague optimism or speculation about future initiatives. The tell is the rigid formula, not the mere mention of challenges.
- **Leads treating list/broad titles as proper nouns** — e.g. "Catchment area (health) refers to..." where the article title isn't a proper name but is introduced as if it were a defined standalone entity.
- **Non-existent shortcuts** — fabricated Wikipedia policy shortcuts (e.g. a made-up "WP:NOTELOCAL") pasted into discussions, sometimes with boldface misuse and rule-of-three alongside.

## Language and grammar

- **High-density "AI vocabulary"** (clusters change by model era):
  - 2023–mid 2024 (GPT-4 era): additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulous/meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant.
  - Mid 2024–mid 2025 (GPT-4o era): align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant.
  - Mid 2025+ (GPT-5 era): emphasizing, enhance, highlighting, showcasing (plus the notability/attribution words above).
  - One or two of these words may be coincidence; many of them together, post-2022, is one of the strongest tells.
- **Avoidance of basic copulatives** — swapping "is"/"are" for "serves as," "stands as," "marks," "represents [a]," or swapping "has" for "boasts/features/offers [a]." Note: this does *not* apply to normal Wikipedia lead sentences ("X is a..."), since those are common in training data.
- **Negative parallelisms** —
  - "Not just X, but also Y" / "not only... but..." / "it's not just..., it's..." — used to sound balanced or profound.
  - "Not X, but Y" / "it's not X, it's Y" / "no X, no Y, just Z" — flatly denying the first trait.
- **Rule of three** — "adjective, adjective, and adjective" or "phrase, phrase, and phrase," used to make shallow analysis look comprehensive.
- **Elegant variation** — compulsively swapping a repeated noun for synonyms (protagonist/key player/eponymous character) due to a model's repetition penalty, rather than just reusing the name as a human writer would. Doesn't apply if content was generated in separate, isolated edits.

## Style

- **Title case in headings** — capitalizing every main word, against Wikipedia's own style guide.
- **Overuse of boldface** — mechanically bolding repeated terms, "key takeaways" style, inherited from readmes/slide decks/listicles.
- **Inline-header vertical lists** — bullet/number + bold mini-header + colon + description, instead of prose or proper wikitext list formatting. Non-standard bullet markers (•, -, –, #, emoji) are also a tell when copy-pasted as plain text.
- **Emoji** — decorating headings or bullets (🧠, 🪷, 🕰️, 🚨), most common on talk pages and in chatbot-assisted arguments.
- **Overuse of em dashes** — more frequent than typical human prose of the same genre, used where commas/colons/parentheses/hyphens would normally go, often in formulaic "punched-up" parallel clauses. More common in discussion pages than articles. Some newer models (e.g. GPT-5.1) have been tuned to suppress this.
- **Unusual use of tables** — small, unnecessary tables for things better expressed as prose.
- **Curly quotation marks/apostrophes** (“ ” ‘ ’) instead of straight ones — a real but weak signal since Word, macOS, iOS, and grammar tools also auto-convert to curly quotes; Gemini and Claude models typically don't produce curly quotes at all.
- **Subject lines** — stray "Subject: ..." text (meant for an email client) pasted into a talk page or unblock request.
- **Skipping heading levels** — starting at `===` without a `==` above it; a manually-formatted page is very unlikely to do this because it violates accessibility guidelines.
- **Thematic breaks before headings** — stray `----` (horizontal rule) inserted before each heading, a Markdown habit leaking into wikitext.

## Communication intended for the user (leftover chatbot text)

- **Collaborative/chatty phrasing** pasted straight into content or comments: I hope this helps, Of course!, Certainly!, You're absolutely right!, Would you like..., is there anything else, let me know, more detailed breakdown, here is a. Sometimes includes the model explicitly naming Wikipedia policies as if coaching the user.
- **Knowledge-cutoff / source-gap disclaimers** — as of [date], up to my last training update, as of my last knowledge update, while specific details are limited/scarce, not widely available/documented/disclosed, in the provided/available sources, based on available information. When about a person's private life specifically: "maintains a low profile," "keeps personal details private" — this is speculative, not sourced.
- **Phrasal templates / placeholder text** — unfilled Mad-Libs-style blanks ("[Entertainer's Name]", "[Describe the specific section...]"), placeholder dates in citations ("2025-XX-XX"), placeholder URLs ("INSERT_SOURCE_URL", "PASTE_SPOTIFY_TRACK_URL_HERE"). Also comments like "Add if available with citation" left in infobox fields.

## Markup

- **Use of Markdown in wikitext** — asterisks/underscores for bold/italic instead of wiki single-quotes, `#` instead of `==` for headings, `()`-style links instead of `[[ ]]`, `---`/`***` instead of `----` for breaks. Happens because chatbot system prompts (e.g. Claude's own, historically) instruct Markdown output by default, and wikitext is rare in training data relative to Markdown.

## Notes on reliability

- A 2025 preprint found heavy LLM users correctly identify AI-generated text about 90% of the time; people who don't use LLMs much do only slightly better than chance in either direction. Don't over-trust your own gut, and don't rely solely on automated AI-detection tools (e.g. GPTZero) — they beat random chance but have real error rates and can be fooled by paraphrasing or formatting changes.
- Writers sometimes adjust behavior to avoid AI accusations, or get defensive about using AI-associated phrasing that they used before LLMs existed — don't assume intent from style alone.
