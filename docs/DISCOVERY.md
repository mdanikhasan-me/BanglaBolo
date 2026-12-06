# Discovery and search strategy

## Observed baseline

On 2026-12-07, the five existing public pages returned HTTP 200 and had self-canonicals and a single H1. The root-host robots.txt returned 404, which is not a crawl prohibition; the project subdirectory robots.txt is not the authoritative robots policy. Generic competitor search and a quoted brand query did not surface this project in the sampled results; the latter instead surfaced an unrelated language-learning site. This is not proof of deindexing or an engine-wide ranking measurement.

## Search surfaces

- Google, Gemini search grounding and AI Overviews: publish useful indexed pages with descriptive headings, stable internal links, accurate schema and evidence. No special AI schema is required.
- Bing, Copilot and participating IndexNow engines: submit only changed canonical pages after publication, with the scoped public verification key. Check Bing Webmaster Tools' AI Performance report after ownership verification.
- ChatGPT search, Claude search, Perplexity: public semantic HTML, exact source text and factual evidence; allow search crawlers, no bot-specific alternative copy. Root robots authority is a host-level constraint.
- Skill directories: support the documented skills CLI and public repository. Skills.sh ranking reflects real installations; no synthetic install traffic.
- Human trust: independent Bengali-reader evaluations, real use cases and issue feedback; no fake reviews, ratings, backlinks or keyword-stuffed pages.

## Measurement

Use the automated discovery gate for verifiable technical requirements and Lighthouse for lab SEO and accessibility. Neither measures actual rankings. Google Search Console and Bing Webmaster Tools require ownership verification. Track indexed pages, impressions, clicks, query groups, citations where reported, organic visits and real skill adoption. Sample generic prompts without mentioning the brand and record dated citations across AI engines. Never conflate crawler permission with citation or ranking. No fabricated search volume or authority score.

## Official references

- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- https://developers.google.com/search/docs/essentials/spam-policies
- https://developers.google.com/search/docs/appearance/structured-data/video
- https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- https://www.bing.com/webmasters/help/bing-webmaster-guidelines-30fba23a
- https://www.indexnow.org/documentation
- https://developers.openai.com/api/docs/bots
- https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- https://docs.perplexity.ai/guides/bots
- https://skills.sh/docs/cli
- https://skills.sh/docs/faq
