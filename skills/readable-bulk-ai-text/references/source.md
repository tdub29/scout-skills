# Source and evidence

Shreya Shankar (@sh_reya), "Five Principles for Generating Readable AI Text in Bulk", Full Stack Data
Lab blog, Oct 29 2026. https://fsdatalab.github.io/blog/agent-text-at-scale/ (also an X article).
Every link in the post was followed on Nov 1 2026. What each one added beyond the post is below.

## Per-link findings

| Link | Read how | What it adds |
|---|---|---|
| fsdatalab.github.io/blog/agent-text-at-scale | full page | Full rewritten Duolingo cards (template `Users <verb> ..., e.g., <example>`); interactive figure links card, bar and review list. Note 8 says "Figure 4" but means Figure 3. |
| Bever 1970 (no link; OUP reprint, secondary sources) | secondary | NVN is Strategy A; Strategy B: the first N-V-(N) clause is taken as the main clause. Origin of "The horse raced past the barn fell". |
| doi 10.1016/0010-0285(82)90008-1 Frazier and Rayner 1982 | abstract and reviews (Elsevier paywall) | Readers commit to the simplest parse (minimal attachment, late closure) and pay a reading-time cost at the word that disproves it. Write the simplest true structure; avoid misleading openings. |
| nngroup F-shaped pattern (2006) and 2017 update | full page | First words of each line get the most fixations; readers skip what they miss without knowing. Scan patterns: layer-cake, spotted, marking, **bypassing (skipping repeated opening words of list items)**, commitment (rare). Fixes: key points first, headings that start with the 2 most informative words, bold key words, descriptive link text, bullets, cut extra content. |
| nngroup First 2 Words (2009) | full page | Study measured the first 11 characters; often only about 2 words land, 1 if long. 35% of tested links were unpredictable from those characters. Weak leads: bland words, coined terms, filler first (Chase "Introducing" 0% predicted). Strong: plain, specific, conventional, user-oriented. Numerals fit more meaning. The full item must predict its destination, differ from siblings, and not overpromise. |
| nngroup layer-cake, how-people-read-online, numerals, fancy-formatting (linked from F-pattern page) | full pages | Subheadings cover all and only their section, using the body's own words. Write numbers as numerals (`2,692 users` beats `thousands`). Ad-like styling gets skipped: 86% missed the Census population figure shown in big red type; branded labels ("Population Clock") lost to plain ones. |
| Springer 10.3758/BF03198303 Frazier et al. 1984 | full PDF | Parallelism sped the second clause for every contrast tested: active vs passive, direct object vs sentential complement, shifted vs unshifted heavy NP, **agent vs theme, animate vs inanimate subject**. So keep the same kind of subject across items, not just the same word order. |
| doi 10.1016/j.jml.2010.01.001 Sturt, Keller, Dubey 2010 | title, OpenAlex and S2 metadata (PDF host returns 403) | As the post says: the parallelism benefit holds without "and" joining the phrases, i.e. across adjacent separate items. |
| asd-ste100.org/about (403) and asd-europe "basics of STE" | official summary page plus secondary | Active voice; one instruction per sentence; no unneeded synonyms or jargon; consistency across documents and teams; about 900 approved words; one word, one meaning, one part of speech ("test" is a noun only). Secondary sources: procedural sentences at most 20 words, descriptive at most 25. |
| nngroup 10 usability heuristics | full page | H4: users should not wonder whether different words mean the same thing; keep internal consistency (within the product) and external (industry conventions). H2: users' words, not internal jargon; natural order. H8: every extra unit competes with the relevant ones. |
| github.com/ollama/ollama issues #19359, #19342, #19375, #19340 | gh CLI | Real titles are long and specific (version ranges, flags, error text). The Notion summaries lost that specificity while adding inconsistent openers. Keep the distinguishing specifics (versions, commands) when shortening. |
| perplexity.ai/discover | live browser read, Nov 1 2026 | All 12 headlines: subject, present-tense verb, object, at most about 60 characters, attribution as a trailing clause ("..., sources say"), source count in a fixed slot ("43 sources"). |
| doi 10.1145/22949.22950 Mackinlay 1986 | abstract (OpenAlex) | Expressiveness: a presentation expresses all the facts and only the facts. Effectiveness: the information is more readily perceived. |
| courses.cs.washington.edu/cse512/24sp (Heer) and its Data and Image Models slides | page plus slide text | Adds **Principle of Consistency** (properties of the image match properties of the data: ordered data gets ordered encodings) and **Principle of Importance Ordering** (most important information in the most effective encoding). Data types N, O, Q. |
| doi 10.1016/j.cognition.2009.06.007 Kousta, Vinson, Vigliocco 2009 | abstract summary (Elsevier paywall) | Emotional valence speeds word processing with no positive vs negative asymmetry once lexical variables are controlled; earlier asymmetry claims came from uncontrolled variables and sampling bias. |
| github.com/fsdatalab | site nav | Lab profile only; no extra content. |

## Not read in full

Frazier and Rayner 1982, Sturt et al. 2010 and Kousta et al. 2009 sit behind Elsevier or a blocked
host; findings above come from abstracts, metadata and secondary reviews. Bever 1970 has no link and
was read through secondary sources. The ASD-STE100 Issue 9 spec itself was not downloaded.
