<p align="center"><img src="assets/logo.svg" alt="Bangla Humanizer logo" width="68" height="68"></p>

<p align="center"><a href="https://mdanikhasan-me.github.io/bangla-humanizer/#showcase"><img src="assets/banglabolo.gif" alt="Bangla Humanizer animated introduction" width="900"></a></p>

# Bangla Humanizer

**Free open-source Bangla AI humanizer skill for Claude Code, Codex, Cursor, Copilot, Gemini CLI, Antigravity, and MCP.**

[![Language: bn-BD](assets/badges/language.svg)](#how-it-works)
[![Format: Agent Skill](assets/badges/skill.svg)](#quick-install)
[![Checker: Python](assets/badges/checker.svg)](#punctuation-and-unicode-checker)
[![Checker: 24 tests](assets/badges/tests.svg)](#testing-and-evaluation)

[Download skill ZIP](https://github.com/mdanikhasan-me/bangla-humanizer/releases/latest/download/bangla-humanizer-skill.zip) · [Quick install](#quick-install) · [Before and after](#before-and-after) · [MCP server](#remote-mcp-server) · [Website](https://mdanikhasan-me.github.io/bangla-humanizer/) · [বাংলায় পড়ুন](https://mdanikhasan-me.github.io/bangla-humanizer/bn/)

Bangla Humanizer *(formerly BanglaBolo)* helps AI agents write Bengali the way people in Bangladesh actually speak and write. It is a free MIT-licensed `SKILL.md` package that runs on your existing AI model with no separate API key.

Use it to humanize AI-generated Bangla from ChatGPT, Claude, or Gemini, rewrite stiff English-to-Bangla translations, convert Banglish into Bengali script, or adjust casual, professional, and formal registers (`আপনি`, `তুমি`, `তুই`).

## Why AI-written Bangla sounds robotic

Most AI models produce grammatically valid Bengali that still feels translated from English:

- Literal calques and heavy abstract nouns (`আবেদন গ্রহণ প্রক্রিয়া সম্পন্ন করা`, `অবগত করা`) instead of plain Bangladeshi verbs (`আবেদন নেওয়া`, `জানানো`).
- Unnatural register slips that mix `সাধু` and `চলিত` forms or switch between `আপনি` and `তুমি`.
- Indian Bengali word choices where a Bangladeshi reader expects familiar `bn-BD` vocabulary.
- Bookish translations of everyday software words (`খসড়া সংরক্ষণ`) instead of what Bangladeshi users say (`ড্রাফট সেভ`).
- Mechanical transitions and repetitive sentence structures.

Bangla Humanizer fixes these problems at the clause and paragraph level while keeping every fact, number, date, and intent intact. If a sentence already sounds natural, it leaves it alone.

## Quick install

### Skills CLI (recommended)

Install into Claude Code, Codex, Cursor, Windsurf, Copilot, Gemini CLI, OpenClaw, or Antigravity with one command using the [skills CLI](https://skills.sh/docs/cli):

```sh
npx skills add mdanikhasan-me/bangla-humanizer
```

### Claude Code plugin marketplace

This repository includes native plugin manifests for Claude Code (`.claude-plugin/`), Codex (`.codex-plugin/`), Cursor (`.cursor-plugin/`), GitHub Copilot (`.copilot-plugin/`), and universal agents (`.agents/plugins/`).

In Claude Code:

```text
/plugin marketplace add mdanikhasan-me/bangla-humanizer
/plugin install bangla-humanizer@bangla-humanizer
```

### Manual ZIP install (no Node.js needed)

1. [Download `bangla-humanizer-skill.zip`](https://github.com/mdanikhasan-me/bangla-humanizer/releases/latest/download/bangla-humanizer-skill.zip).
2. Extract the archive.
3. Move the `bangla-humanizer` folder into your agent's skill directory:

| Agent | Personal skill directory |
| --- | --- |
| Claude Code | `~/.claude/skills/bangla-humanizer/` |
| Codex / Universal | `~/.agents/skills/bangla-humanizer/` |
| Cursor | `~/.cursor/skills/bangla-humanizer/` |
| Antigravity | `~/.gemini/config/skills/bangla-humanizer/` |

On Windows, `~` means your user profile folder (`C:\Users\<name>\`). The ZIP includes `SKILL.md`, all five Bangladesh writing references, the optional Python punctuation checker, and the MIT license.

### ChatGPT, Claude web, and Gemini web

Attach [`SKILL.md`](SKILL.md) to any chat and ask the model to follow it. Attach a file from [`references/`](references/) when you want extra examples for chat wording or regional usage.

### Direct URL discovery

Compatible clients can also discover the SHA-256-verified archive directly from the website's [Agent Skills discovery index](https://mdanikhasan-me.github.io/bangla-humanizer/.well-known/agent-skills/index.json):

```sh
npx skills add https://mdanikhasan-me.github.io/bangla-humanizer/ --list
```

## Usage

Invoke `/bangla-humanizer` (or ask your agent to use Bangla Humanizer) and name the reader and goal:

```text
Use bangla-humanizer to rewrite this message for a friend in Bangladesh.
Keep the meaning and the casual tone.
```

```text
Use bangla-humanizer to translate this product description into natural Bangladeshi Bengali.
Keep every price, condition, and technical spec unchanged.
```

```text
Use bangla-humanizer to convert this Banglish message into Bengali script.
Keep the exact tone and uncertainty.
```

```text
Use bangla-humanizer to edit this notice so it reads clearly and politely.
Leave sentences that already sound natural unchanged.
```

## Before and after

### Everyday message

| AI or stiff Bangla | With Bangla Humanizer |
| :--- | :--- |
| আমি তোমাকে কাজটি আজ শেষ করতে বলিনি। আমি শুধু জানতে চাইছি কাজটি কখন শেষ হতে পারে। | আজকে কাজটা শেষ করতে বলিনি। শুধু জানতে চাইছি, কখন শেষ হতে পারে? |

The speaker asks when the work might finish without adding a deadline.

### Formal request

| AI or stiff Bangla | With Bangla Humanizer |
| :--- | :--- |
| স্যার, ব্যক্তিগত কিছু সমস্যার কারণে নির্ধারিত সময়ের মধ্যে অ্যাসাইনমেন্টটি সম্পন্ন করা আমার পক্ষে সম্ভব হচ্ছে না। এমতাবস্থায়, অ্যাসাইনমেন্ট জমাদানের সময়সীমা আরও দুই দিন বৃদ্ধি করার জন্য আপনার কাছে বিনীত অনুরোধ জানাচ্ছি। | স্যার, ব্যক্তিগত কিছু সমস্যার কারণে নির্ধারিত সময়ের মধ্যে অ্যাসাইনমেন্টটি শেষ করতে পারছি না। জমা দেওয়ার জন্য আরও দুই দিন সময় পেলে উপকৃত হতাম। |

The message stays respectful and cuts official filler.

### Customer support

| AI or stiff Bangla | With Bangla Humanizer |
| :--- | :--- |
| আপনি যে সমস্যাটির সম্মুখীন হচ্ছেন, সেটি পুনরায় ঘটলে অনুগ্রহপূর্বক আমাদের অবগত করুন। | সমস্যাটা আবার হলে দয়া করে আমাদের জানাবেন। |

### Software copy

| AI or stiff Bangla | With Bangla Humanizer |
| :--- | :--- |
| সফটওয়্যারটি ইমেইলের খসড়া প্রস্তুত করে সংরক্ষণ করতে সক্ষম। ব্যবহারকারীর অনুমোদন ব্যতীত এটি ইমেইল প্রেরণ করে না। | সফটওয়্যারটা ইমেইল লিখে ড্রাফট হিসেবে সেভ করে রাখতে পারে। ব্যবহারকারী অনুমতি না দিলে ইমেইল পাঠায় না। |

Familiar software terms (`ড্রাফট`, `সেভ`) make the UI clear while keeping the permission rule exact.

### Banglish to Bangla

| Banglish input | With Bangla Humanizer |
| :--- | :--- |
| kalke ashbo kina ekhono sure na, raat e janabo. | কালকে আসব কি না এখনো শিওর না, রাতে জানাব। |

### Already natural text

| Input | With Bangla Humanizer |
| :--- | :--- |
| আজকে একটু দেরি হবে। বাসায় পৌঁছে জানাব। | আজকে একটু দেরি হবে। বাসায় পৌঁছে জানাব। |

These examples show the intended editing style. They are not independent benchmark results.

## বাংলা সারাংশ

**Bangla Humanizer** হলো Claude Code, Codex, Cursor, ChatGPT ও অন্যান্য AI এজেন্টের জন্য তৈরি একটি ফ্রি ওপেন-সোর্স **বাংলা হিউম্যানাইজার স্কিল**।

- AI দিয়ে লেখা রোবোটিক বা অনুবাদ-নির্ভর বাংলাকে বাংলাদেশের স্বাভাবিক প্রমিত চলিত বাংলায় রূপান্তর করে।
- মূল তথ্য, সংখ্যা, তারিখ, শর্ত ও বক্তার উদ্দেশ্য ঠিক রাখে।
- সম্পর্ক অনুযায়ী `আপনি`, `তুমি` ও `তুই` ঠিক রাখে।
- **বাংলিশ (Banglish)** লেখা বুঝে স্বাভাবিক বাংলা লিপিতে রূপান্তর করে।
- আলাদা কোনো পেইড API লাগে না; আপনার ব্যবহৃত AI মডেলেই কাজ করে।

বাংলায় সম্পূর্ণ নির্দেশিকা পড়ুন: [AI দিয়ে লেখা বাংলা স্বাভাবিক করার উপায়](https://mdanikhasan-me.github.io/bangla-humanizer/bn/bangla-humanizer/)।

## Remote MCP server

This repository also includes a remote [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server in [`mcp/`](mcp/README.md) built for Cloudflare Workers' free tier. It exposes seven read-only tools:

| Tool | Purpose |
| --- | --- |
| `humanize_bangla` | Prepare instructions to humanize AI-generated Bengali into natural `bn-BD` |
| `translate_to_bangla` | Prepare natural Bangladeshi Bangla translation instructions |
| `rewrite_bangla` | Prepare targeted editing instructions without unnecessary rewrites |
| `convert_banglish` | Prepare Banglish-to-Bengali reconstruction instructions |
| `check_bangla_quality` | Prepare qualitative review criteria for idiom, register, and meaning |
| `adapt_bangla_tone` | Prepare audience and tone adaptation instructions |
| `bangla_humanizer_capabilities` | List tools and execution boundaries |

The server does not call an external LLM API and does not store submitted text. Read the [MCP server guide](https://mdanikhasan-me.github.io/bangla-humanizer/mcp/) or [`mcp/README.md`](mcp/README.md).

## How it works

1. **Read the situation:** Identify the speaker, reader, relationship, medium, and goal. Pick `আপনি`, `তুমি`, or `তুই` based on the real relationship.
2. **Lock the meaning:** Keep every fact, number, date, condition, negation, and level of certainty exact.
3. **Choose natural Bangladeshi wording:** Pick familiar Bangladeshi verbs and domain terms instead of dictionary translations.
4. **Edit only what sounds off:** Rebuild awkward clauses and leave already natural lines unchanged.
5. **Verify as the reader:** Check flow, register, and punctuation before returning the final Bangla text.

Core rules live in [`SKILL.md`](SKILL.md). Extra references live in [`references/`](references/):

- [`references/bd-composition.md`](references/bd-composition.md): Core Bangladeshi composition decisions
- [`references/contextual-decisions.md`](references/contextual-decisions.md): Vocabulary by domain and thought flow checks
- [`references/natural-bangla.md`](references/natural-bangla.md): Structural examples and common failure modes
- [`references/chat-expressions.md`](references/chat-expressions.md): Everyday chat markers and pragmatic risks
- [`references/region-usage.md`](references/region-usage.md): Bangladesh and West Bengal word usage with caveats

## Punctuation and Unicode checker

The optional Python script checks UTF-8 Bangla text for mechanical issues without changing the file. It requires Python 3.8 or newer and zero third-party packages:

```sh
python scripts/check_punctuation.py passage.txt
```

Protect literal URLs, code, or quotes when needed:

```sh
python scripts/check_punctuation.py passage.txt --protect 'https://example.org/a—b'
```

It checks dash punctuation (`U+2013`, `U+2014`, `U+2015` outside ranges), non-NFC Unicode, zero-width spaces, BOM markers, mixed Bengali/ASCII digits, spacing issues, and ASCII substitutes for the Bengali danda (`।`). You can also run the exact same checker locally in your browser on the [free Bangla punctuation checker](https://mdanikhasan-me.github.io/bangla-humanizer/bangla-punctuation-checker/) page.

## Testing and evaluation

Run the 24 unit tests for the punctuation checker:

```sh
python -m unittest discover -s tests -v
```

Run the MCP server unit tests:

```sh
cd mcp && npm test
```

The checker verifies mechanical punctuation and Unicode rules only. It does not score writing naturalness. To evaluate writing quality honestly, run the same model with and without Bangla Humanizer on the public [20-case evaluation challenge](https://mdanikhasan-me.github.io/bangla-humanizer/evaluation/challenge.json) and have Bangladeshi readers compare outputs blind. See [`docs/BENCHMARK.md`](docs/BENCHMARK.md).

## Repository structure

| Path | Contents |
| --- | --- |
| [`SKILL.md`](SKILL.md) | Core Bangla humanizer agent skill instructions |
| [`references/`](references/) | Five optional Bangladeshi Bengali writing references |
| [`scripts/check_punctuation.py`](scripts/check_punctuation.py) | Optional zero-dependency UTF-8 punctuation and Unicode checker |
| [`tests/test_punctuation.py`](tests/test_punctuation.py) | 24 unit tests for the checker |
| [`mcp/`](mcp/) | Free-hostable Cloudflare Workers remote MCP server |
| [`.claude-plugin/`](.claude-plugin/) | Native Claude Code plugin and marketplace manifests |
| [`.codex-plugin/`](.codex-plugin/), [`.cursor-plugin/`](.cursor-plugin/), [`.copilot-plugin/`](.copilot-plugin/), [`.agents/plugins/`](.agents/plugins/) | Native plugin manifests for Codex, Cursor, Copilot, and Antigravity |
| [`skills.sh.json`](skills.sh.json) | Skills CLI grouping metadata |
| [`website/`](website/) | Static documentation site, bilingual guides, and browser checker |

## Documentation and free tools

- [Bangla Humanizer homepage](https://mdanikhasan-me.github.io/bangla-humanizer/)
- [বাংলা হিউম্যানাইজার (বাংলা হোমপেজ)](https://mdanikhasan-me.github.io/bangla-humanizer/bn/)
- [AI দিয়ে লেখা বাংলা স্বাভাবিক করার উপায়](https://mdanikhasan-me.github.io/bangla-humanizer/bn/bangla-humanizer/)
- [How to humanize AI-generated Bangla](https://mdanikhasan-me.github.io/bangla-humanizer/bangla-humanizer/)
- [Bangla humanizer prompts for ChatGPT, Claude, and Gemini](https://mdanikhasan-me.github.io/bangla-humanizer/bangla-ai-prompts/)
- [Convert Banglish to Bengali script](https://mdanikhasan-me.github.io/bangla-humanizer/banglish-to-bangla/)
- [Free browser Bangla punctuation and Unicode checker](https://mdanikhasan-me.github.io/bangla-humanizer/bangla-punctuation-checker/)
- [Bangla writing examples: before and after](https://mdanikhasan-me.github.io/bangla-humanizer/bangla-writing-examples/)
- [Install Bangla Humanizer in Claude Code, Codex, and Cursor](https://mdanikhasan-me.github.io/bangla-humanizer/install-bangla-writing-skill/)
- [Remote MCP server guide](https://mdanikhasan-me.github.io/bangla-humanizer/mcp/)
- [Complete skill documentation](https://mdanikhasan-me.github.io/bangla-humanizer/skill-documentation/)
- [Natural Bangladeshi Bengali: sentence structure](https://mdanikhasan-me.github.io/bangla-humanizer/natural-bangla-reference/)
- [Bangla chat expressions and conversational register](https://mdanikhasan-me.github.io/bangla-humanizer/bangla-chat-expressions/)
- [Bangladeshi and West Bengali word usage](https://mdanikhasan-me.github.io/bangla-humanizer/bangla-regional-usage/)
- [Evaluation protocol and 20-case challenge](https://mdanikhasan-me.github.io/bangla-humanizer/evaluation/)
- [Watch the short introduction film](https://mdanikhasan-me.github.io/bangla-humanizer/watch/)
- [About, privacy, and contact](https://mdanikhasan-me.github.io/bangla-humanizer/about/)

Machine-readable endpoints: [`llms.txt`](https://mdanikhasan-me.github.io/bangla-humanizer/llms.txt) · [`llms-full.txt`](https://mdanikhasan-me.github.io/bangla-humanizer/llms-full.txt) · [`skill.json`](https://mdanikhasan-me.github.io/bangla-humanizer/skill.json) · [`examples.json`](https://mdanikhasan-me.github.io/bangla-humanizer/examples.json) · [`.well-known/agent-skills/index.json`](https://mdanikhasan-me.github.io/bangla-humanizer/.well-known/agent-skills/index.json)

## Contributing

If a sentence sounds unnatural, open an issue with the original text, the rewrite, who will read it, and how you would write it. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Creator

Built and maintained by [MD Anik Hasan](https://mdanikhasan.com/about/). Motion design notes for the short intro film are on [mdanikhasan.com/services/branding/](https://mdanikhasan.com/services/branding/).

## License

Released under the [MIT License](LICENSE).
