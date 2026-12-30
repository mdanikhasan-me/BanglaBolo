<p align="center"><img src="assets/logo.svg" alt="BanglaBolo" width="68" height="68"></p>

<p align="center"><a href="https://mdanikhasan-me.github.io/BanglaBolo/#showcase"><img src="assets/banglabolo.gif" alt="BanglaBolo animated introduction" width="900"></a></p>

# BanglaBolo

**A Bangla humanizer and writing skill for AI agents.**

[![Language: bn-BD](assets/badges/language.svg)](#language-and-register)
[![Format: Agent Skill](assets/badges/skill.svg)](#installation)
[![Checker: Python](assets/badges/checker.svg)](#punctuation-checker)
[![Checker: 24 tests](assets/badges/tests.svg)](#testing)

[Download skill](https://github.com/mdanikhasan-me/BanglaBolo/releases/latest/download/banglabolo-skill.zip) · [Installation](#installation) · [Examples](#before-and-after) · [Usage](#usage) · [Website](https://mdanikhasan-me.github.io/BanglaBolo/) · [Releases](https://github.com/mdanikhasan-me/BanglaBolo/releases)

BanglaBolo helps AI agents write Bangla as people use it in Bangladesh. It is a set of writing instructions for your existing model. Use it to rewrite a message, translate a document or convert Banglish into Bengali script. It needs no separate API.

Version 1.0.2 restores the recovered Beta 4 writing core. It gives more precise attention to social relationships, domain vocabulary, connected ideas and meaning preservation.

## Installation

BanglaBolo follows the [Agent Skills](https://agentskills.io/) format. Keep the skill file, reference files and checker together in one directory named `banglabolo`.

### Claude Code and Codex

1. [Download `banglabolo-skill.zip`](https://github.com/mdanikhasan-me/BanglaBolo/releases/latest/download/banglabolo-skill.zip).
2. Extract the archive.
3. Move the extracted `banglabolo` directory into the appropriate personal skill directory. On Windows, `~` refers to your user profile directory.

| Agent | Personal skill directory |
| --- | --- |
| Claude Code | `~/.claude/skills/banglabolo/` |
| Codex | `~/.agents/skills/banglabolo/` |

Other skill-capable agents can import the same directory through their own skill management interface. Installation and automatic activation depend on the host and its version.

The download contains the skill, its references, the optional checker and the license. It does not contain the website, images or animation. Python is only needed if you want to run the checker.

### Skills CLI

If Node.js is available, install from the repository using the [skills CLI](https://skills.sh/docs/cli):

```sh
npx skills add mdanikhasan-me/BanglaBolo
```

Choose your agent when prompted. The ZIP installation above is also available.

The website also exposes a [project-scoped Agent Skills discovery index](https://mdanikhasan-me.github.io/BanglaBolo/.well-known/agent-skills/index.json) with a SHA-256-verified archive for compatible clients.

### Regular chat models

Attach [SKILL.md](SKILL.md) to a conversation and ask the model to follow it. Attach the relevant reference file if the task needs more detailed guidance. A chat model without code execution can still follow the language rules, but cannot run the checker.

## Usage

Ask your agent to use BanglaBolo, then specify the intended reader and what you want done. If the relationship between the speaker and reader is clear from the source, you do not need to spell it out.

```text
Use BanglaBolo to rewrite this message for a friend in Bangladesh.
Keep the meaning and the casual tone.
```

```text
Translate this product description into natural Bangladeshi Bengali.
Keep every price, condition and technical specification unchanged.
```

```text
Use BanglaBolo to edit this notice. Keep it professional and easy
to understand. Leave any sentences that are already natural unchanged.
```


## Before and after

### Everyday message

| Before | With BanglaBolo |
| :--- | :--- |
| আমি তোমাকে কাজটি আজ শেষ করতে বলিনি। আমি শুধু জানতে চাইছি কাজটি কখন শেষ হতে পারে। | আজকে কাজটা শেষ করতে বলিনি। শুধু জানতে চাইছি, কখন শেষ হতে পারে? |

The speaker wants to know when the work might finish. There is no deadline in the request.

### Formal message

| Before | With BanglaBolo |
| :--- | :--- |
| স্যার, ব্যক্তিগত কিছু সমস্যার কারণে নির্ধারিত সময়ের মধ্যে অ্যাসাইনমেন্টটি সম্পন্ন করা আমার পক্ষে সম্ভব হচ্ছে না। এমতাবস্থায়, অ্যাসাইনমেন্ট জমাদানের সময়সীমা আরও দুই দিন বৃদ্ধি করার জন্য আপনার কাছে বিনীত অনুরোধ জানাচ্ছি। | স্যার, ব্যক্তিগত কিছু সমস্যার কারণে নির্ধারিত সময়ের মধ্যে অ্যাসাইনমেন্টটি শেষ করতে পারছি না। জমা দেওয়ার জন্য আরও দুই দিন সময় পেলে উপকৃত হতাম। |

The request stays respectful without unnecessary official-sounding words.

### Software

| Before | With BanglaBolo |
| :--- | :--- |
| সফটওয়্যারটি ইমেইলের খসড়া প্রস্তুত করে সংরক্ষণ করতে সক্ষম। ব্যবহারকারীর অনুমোদন ব্যতীত এটি ইমেইল প্রেরণ করে না। | সফটওয়্যারটা ইমেইল লিখে ড্রাফট হিসেবে সেভ করে রাখতে পারে। ব্যবহারকারী অনুমতি না দিলে ইমেইল পাঠায় না। |

Familiar software terms make the feature easier to recognize. The permission requirement stays intact.

### Banglish

| Before | With BanglaBolo |
| :--- | :--- |
| kalke ashbo kina ekhono sure na, raat e janabo. | কালকে আসব কি না এখনো শিওর না, রাতে জানাব। |

These examples illustrate the intended style. They are not independent benchmark results.

## Remote MCP integration

BanglaBolo also includes a remote [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server for compatible AI clients. It exposes task-specific tools for humanization, translation, rewriting, Banglish conversion, quality review and tone adaptation.

The server is in [`mcp/`](mcp/README.md) and targets Cloudflare Workers' free tier. It does not call a paid language model API: it supplies BanglaBolo's writing instructions to the connected AI model, which performs the actual language task. The server does not persist submitted text.

See the [MCP setup and deployment guide](mcp/README.md). A Cloudflare account is required to publish the remote endpoint. The GitHub deployment workflow also requires Cloudflare API credentials stored as repository Actions secrets.

## How it works

The skill first works out what the speaker means and who will read the text. It then chooses vocabulary for that particular subject. A software developer might naturally use a familiar English technical term, while a family conversation may need no English at all.

Next, the agent arranges the ideas so they read as a connected passage. It checks whether the rewrite has changed a fact, a condition, the level of politeness or the speaker's intention. If the original already sounds natural, it can stay unchanged.

You can specify an everyday, professional or formal tone in your request. The same skill handles each one. For example:

```text
Use BanglaBolo to write this message to my teacher in formal Bangla.
Keep it respectful and easy to understand. Do not change the facts.
```

[SKILL.md](SKILL.md) contains the main instructions. The [contextual writing guide](references/contextual-decisions.md) explains vocabulary choices and sentence flow. The [structural examples](references/natural-bangla.md), [chat expressions](references/chat-expressions.md) and [regional notes](references/region-usage.md) are available for additional context.

## Punctuation checker

The optional Python checker reads UTF-8 text and reports a subset of punctuation and Unicode issues without modifying the file. It does not judge naturalness or meaning.

Run it from the repository directory with Python 3.8 or newer:

```sh
python scripts/check_punctuation.py passage.txt
```

Protect exact URLs, code or other immutable spans if necessary:

```sh
python scripts/check_punctuation.py passage.txt --protect 'https://example.org/a—b'
```

| Check | What it reports |
| --- | --- |
| Dash punctuation | U+2013, U+2014 and U+2015 outside recognized ranges or protected spans |
| Unicode | Non-NFC sequences, zero-width spaces and U+FEFF |
| Digits | Mixed Bengali and ASCII digits within a numeric token |
| Spacing and danda | Selected spacing problems and possible ASCII substitutes for the Bengali danda |

Conventional hyphens such as Python-এ and দু-একবার are allowed. Exact quotes and unchanged text should not be checked as new writing. Some findings are heuristic and need a contextual review.

Exit codes: `0` no findings, `1` findings, `2` input or usage error.

## Testing

Run the checker tests:

```sh
python -m unittest discover -s tests -v
```

The test suite contains 24 unit tests for the checker. To evaluate writing quality, compare the same model with and without BanglaBolo under identical prompts and settings, then ask Bangladeshi readers to assess naturalness, register and meaning preservation without knowing which output used the skill.

Version 1.0.1 incorporates feedback from the maintainer on conversational and formal writing. An independent comparison of writing quality has not been completed. See [evaluation notes](docs/BENCHMARK.md) and [checker test runs](https://github.com/mdanikhasan-me/BanglaBolo/actions/workflows/checker.yml).

## Repository structure

| Path | Contents |
| --- | --- |
| [`SKILL.md`](SKILL.md) | Core writing instructions |
| [`references/contextual-decisions.md`](references/contextual-decisions.md) | Vocabulary, tone and sentence flow |
| [`references/natural-bangla.md`](references/natural-bangla.md) | Sentence structure and failure modes |
| [`references/chat-expressions.md`](references/chat-expressions.md) | Conversational wording |
| [`references/region-usage.md`](references/region-usage.md) | Register and regional guidance |
| [`scripts/check_punctuation.py`](scripts/check_punctuation.py) | Optional UTF-8 text checker |
| [`tests/test_punctuation.py`](tests/test_punctuation.py) | Checker unit tests |
| [`.github/workflows/checker.yml`](.github/workflows/checker.yml) | GitHub Actions test configuration |

## Downloads and releases

Use [banglabolo-skill.zip](https://github.com/mdanikhasan-me/BanglaBolo/releases/latest/download/banglabolo-skill.zip) to install BanglaBolo. GitHub's automatically generated source archives are for development and include the rest of the repository. The installable ZIP excludes the website and all promotional media.

## Contributing

If a line sounds awkward, share the original text, the output, the intended reader and how you would say it instead. Explain any change in meaning or tone. Examples the model should leave unchanged are also useful.

See [CONTRIBUTING.md](CONTRIBUTING.md) for reporting issues and testing changes.

## Free Bengali writing resources

- [Browser punctuation checker](https://mdanikhasan-me.github.io/BanglaBolo/bangla-punctuation-checker/). checks mechanical punctuation, Unicode and spacing locally without sending text to a server.
- [20-case evaluation challenge](https://mdanikhasan-me.github.io/BanglaBolo/evaluation/challenge.json). public writing prompts with meaning-preservation criteria, not independent scores.

## Documentation and examples

- [AI দিয়ে লেখা বাংলা স্বাভাবিক করার উপায় (বাংলায় নির্দেশিকা)](https://mdanikhasan-me.github.io/BanglaBolo/bn/bangla-humanizer/)
- [How to humanize AI-generated Bangla](https://mdanikhasan-me.github.io/BanglaBolo/bangla-humanizer/)
- [Convert Banglish to Bengali script](https://mdanikhasan-me.github.io/BanglaBolo/banglish-to-bangla/)
- [Bangla writing examples: before and after](https://mdanikhasan-me.github.io/BanglaBolo/bangla-writing-examples/)
- [Install BanglaBolo in Claude Code and Codex](https://mdanikhasan-me.github.io/BanglaBolo/install-bangla-writing-skill/)
- [BanglaBolo skill documentation](https://mdanikhasan-me.github.io/BanglaBolo/skill-documentation/)
- [Natural Bangladeshi Bengali: sentence structure](https://mdanikhasan-me.github.io/BanglaBolo/natural-bangla-reference/)
- [Bangla chat expressions and conversational register](https://mdanikhasan-me.github.io/BanglaBolo/bangla-chat-expressions/)
- [Bangladeshi and West Bengali word usage](https://mdanikhasan-me.github.io/BanglaBolo/bangla-regional-usage/)
- [How BanglaBolo is evaluated](https://mdanikhasan-me.github.io/BanglaBolo/evaluation/)
- [Watch the BanglaBolo introduction](https://mdanikhasan-me.github.io/BanglaBolo/watch/)

[Machine-readable skill manifest](https://mdanikhasan-me.github.io/BanglaBolo/skill.json) · [Curated examples](https://mdanikhasan-me.github.io/BanglaBolo/examples.json)

## Creator

I’m [MD Anik Hasan](https://mdanikhasan.com/about/). I built and maintain BanglaBolo. I also made the intro film and wrote about the [motion design for BanglaBolo and Salty Steak](https://mdanikhasan.com/services/branding/).

## License

Released under the [MIT License](LICENSE).