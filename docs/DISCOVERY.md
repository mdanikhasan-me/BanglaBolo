# Discovery and search strategy

## December 31, 2026 audit and rename (`BanglaBolo` to `bangla-humanizer`)

An empirical audit across Google Search (Bangladesh and US), Google AI Overviews, Google AI Mode, ChatGPT Search, Gemini, Firecrawl Developer Skill Index, `skills.sh`, GitHub Search, and `is-agentic` identified seven discoverability blockers under the previous name `BanglaBolo`:

1. **Brand collision:** Google searches for `BanglaBolo` returned unrelated commercial Bengali learning sites (`banglabolo.io` and `banglabolo.com`).
2. **Slug mismatch:** On GitHub search for `"bangla humanizer"`, an exact-match 0-star repo outranked `BanglaBolo`.
3. **Missing `SKILL.md` search terms:** The previous frontmatter description did not mention `humanize`, `humanizer`, `AI`, `Bengali`, `Claude`, or `Codex`, leading to 0/15 visibility in Firecrawl's skill search.
4. **Missing GitHub topics:** Google AI Mode explicitly crawled `github.com/topics/ai-humanizer`, `humanize-text`, and `humanize-ai-text` and concluded no dedicated Bangla humanizer repo existed.
5. **Missing agent plugin manifests and `skills.sh` listing:** Top humanizer skills ship native manifests for Claude Code, Codex, Cursor, Copilot, and universal agents and appear on `skills.sh`.
6. **Stale documentation mirrors:** `website/skill-documentation/` and `website/llms-full.txt` lagged behind the Beta 4 `SKILL.md`, and `references/bd-composition.md` was omitted from the discovery archive.
7. **Missing host root:** `mdanikhasan-me.github.io` returned HTTP 404 at root, so root-level `/robots.txt`, `/sitemap.xml`, `/llms.txt`, and `/.well-known/agent-skills/index.json` did not resolve.

### Actions implemented in v1.1.0

- Renamed repository, local folder, skill slug, release ZIP, and GitHub Pages URL to `bangla-humanizer` (`Bangla Humanizer`), preserving GitHub's native redirect from `github.com/mdanikhasan-me/BanglaBolo`.
- Maximized all 20 GitHub repository topics, added bilingual English and Bangla repo description, and enabled Discussions.
- Added native plugin manifests (`.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.copilot-plugin/`, `.agents/plugins/`), updated `skills.sh.json`, and added `CITATION.cff`.
- Synced all five reference files and `SKILL.md` into the discovery archive, release ZIP, `website/skill-documentation/`, `llms.txt`, and `llms-full.txt`.
- Expanded the GitHub Pages site from 13 to 17 canonical pages with `/bn/`, `/bangla-ai-prompts/`, `/mcp/`, and `/about/`, updated JSON-LD schemas to v1.1.0 with verified entity properties, and added reciprocal `hreflang` links.

## Search surfaces

- **Google Search, AI Overviews, and Gemini:** Clean static HTML, descriptive headings, reciprocal `hreflang` (`en`, `bn-BD`), accurate JSON-LD (`SoftwareSourceCode`, `SoftwareApplication`, `WebSite`, `Person`, `BreadcrumbList`, `VideoObject`), and honest evaluation notes.
- **Bing, Copilot, and IndexNow:** Automated IndexNow notifications in `.github/scripts/discovery.py submit` after live deployment verification.
- **ChatGPT, Claude, and Perplexity:** Public crawlable HTML, clean `llms.txt` with explicit when-to-use guidance, `llms-full.txt`, and third-party directory and awesome-list presence.
- **Skill directories:** `skills.sh`, `.claude-plugin/marketplace.json`, `.well-known/agent-skills/index.json`, and community skill directories. No synthetic install traffic or fake reviews.
