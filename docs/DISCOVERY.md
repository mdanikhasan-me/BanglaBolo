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

## Marketing Skills 2.14.31 execution

Applied uploaded package's ai-seo (citations versus recommendation rate, extractability, third-party presence), SEO audit (indexation first), content strategy (linkable original assets), free tools (solve one problem), site architecture (static internal links), schema (accurate machine-readable tool identity), analytics (measure separately), link building (relevant editorial placements), competitor profiling (observed claims only), and directory submissions (approval and no duplicate submissions). The website already had a Bengali guide and 12 sitemap URLs before this change. Added a privacy-preserving browser port of the actual mechanical checker, and a 20-case open writing challenge with explicit invariants. No writing quality result has been fabricated.

### Distribution ledger

- AgentSkill.sh: previously submitted and browser-confirmed; public listing https://agentskill.sh/@raw-githubusercontent-com/banglabolo ; category/tag accuracy needs review. No repeat submission.
- AwesomeSkills.dev: earlier timed out, state unknown; verify before resubmitting.
- OpenAgentSkill: submissions unavailable at prior attempt.
- SkillKey: manual submission https://skillkey.org/submit ; existing repository has agent-skills topic. Prepare review request; obtain maintainer approval before third-party submission.
- Skills.sh: genuine CLI installs determine listing/ranking; do not manufacture telemetry.
- Google Search Console: owner verification and sitemap submission outstanding. No Search Console account access in this session.

### Review packet (not submitted)

Name: BanglaBolo. Category: writing/language. Description: Free MIT-licensed Bengali writing skill for Claude Code, Codex and compatible agents. It rewrites natural Bangladeshi Bengali, translates and converts Banglish with meaning preservation. No separate API. Optional local checker. Source: https://github.com/mdanikhasan-me/BanglaBolo. Installation: https://mdanikhasan-me.github.io/BanglaBolo/install-bangla-writing-skill/. Evidence: https://mdanikhasan-me.github.io/BanglaBolo/evaluation/. Browser utility: https://mdanikhasan-me.github.io/BanglaBolo/bangla-punctuation-checker/.

### Scorecard

Baseline sampled search: ordinary web, Firecrawl and TinyFish 0/5 each; GitHub 2/3, highest observed #5. No query volume, index coverage, actual citations, adoption or link counts are inferred. Re-run the identical brand-free query set after material external change, record actual ranks and citation sources; do not replace it with Lighthouse. Use Search Console impressions/clicks/positions and independent AI prompt sessions as separate metrics. Review authentic sources on competing skills rather than inventing their weaknesses.

### Direct agent discovery

The project serves a v0.2.0 draft Agent Skills index at https://mdanikhasan-me.github.io/BanglaBolo/.well-known/agent-skills/index.json. The archive is built deterministically from the six runtime files only, with SKILL.md at the ZIP root and the corresponding SHA-256 digest. The deployment audit validates archive bytes against the actual source, and public verification downloads the artifact and compares its digest. The index is at a project subpath, not the hostname root: compatible clients can probe the project-relative path, but root-only crawlers will not automatically find it. See https://github.com/cloudflare/agent-skills-discovery-rfc and https://github.com/vercel-labs/skills/blob/main/docs/commands.md. No new GitHub release is created.

### Performance correction, 2026-12-07

The previous mobile Lighthouse report (run 47691064192) measured 87 performance, 3.2 s LCP and 20,876 KiB transfer, of which 21,037,248 bytes were the original MP4. Preserve the exact original media streams and poster. Set the homepage film preload to none; initiate playback after the initial document load and an idle period on desktop, and only on explicit play for mobile and constrained connections. Add a high-priority poster preload, a mobile zero-media-request regression check, and verify full-resolution playback after interaction. This is a delivery change, not a visual redesign. A new Lighthouse result must be measured before claiming a performance improvement.

### External distribution correction, 2026-12-07

Canonical AgentSkill.sh listing: https://agentskill.sh/@mdanikhasan-me/banglabolo . The live install API returned HTTP 200 and included the three required language references and Python checker. It also returned website/docs/tests and omitted LICENSE; the old direct-URL listing remains incomplete, and the category is still incorrectly development. Do not endorse directory packaging as equivalent to the official six-file archive. The tracked website/SKILL.md mirror was byte-identical to the root SKILL.md and is now generated only at website staging, preventing duplicate repository scanner detection. A license Markdown mirror is included for scanners that exclude extensionless files; directory resynchronization and categorization require third-party verification. No organic rank improvement is claimed. Firecrawl missing-source feedback accepted: 01a24cd8-b5e1-701c-94ba-1f6e5b5aaaec. No indexed status is inferred from it.
