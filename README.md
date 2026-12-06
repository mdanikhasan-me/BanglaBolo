<p align="center"><img src="assets/logo.svg" alt="BanglaBolo" width="68" height="68"></p>

<p align="center"><a href="https://mdanikhasan-me.github.io/BanglaBolo/#showcase"><img src="assets/banglabolo.gif" alt="BanglaBolo animated introduction" width="900"></a></p>

# BanglaBolo

**A Bangla humanizer and writing skill for AI agents.**

[![Language: bn-BD](assets/badges/language.svg)](#language-and-register)
[![Format: Agent Skill](assets/badges/skill.svg)](#installation)
[![Checker: Python](assets/badges/checker.svg)](#punctuation-checker)
[![Checker: 24 tests](assets/badges/tests.svg)](#testing)

[Download skill](https://github.com/mdanikhasan-me/BanglaBolo/releases/latest/download/banglabolo-skill.zip) · [Installation](#installation) · [Examples](#before-and-after) · [Usage](#usage) · [Website](https://mdanikhasan-me.github.io/BanglaBolo/) · [Releases](https://github.com/mdanikhasan-me/BanglaBolo/releases)

Bengali written by language models often sounds translated, even when the grammar is right. BanglaBolo helps Claude Code, Codex and other skill-capable agents write natural Bangla for readers in Bangladesh. It covers everyday conversation, formal Bengali, software terminology and Banglish.

Use it to rewrite AI-generated Bengali, translate into Bangla or turn Banglish into Bengali script. It works with your existing model and needs no separate API.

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

### Everyday Bengali

| Before | With BanglaBolo Skill |
| :--- | :--- |
| আমি তোমাকে কাজটি আজ শেষ করতে বলিনি। আমি শুধু জানতে চাইছি কাজটি কখন শেষ হতে পারে। | আজকে কাজটা শেষ করতে বলি নাই। শুধু জানতে চাইছি যে কখন শেষ হতে পারে? |
| আমি এখনো নিশ্চিত নই যে আগামীকাল আমি উপস্থিত থাকতে পারব কি না। রাতের মধ্যে তোমাকে জানিয়ে দেব। | কালকে আসতে পারব কি না এখনো শিওর না। রাতের মধ্যে জানাব। |
| তুমি যদি বর্তমানে ব্যস্ত থাকো, তাহলে আমরা পরবর্তী কোনো সময়ে এই বিষয়টি নিয়ে আলোচনা করতে পারি। | তুমি এখন ব্যস্ত থাকলে এটা নিয়ে পরে কথা বলতে পারি। |

In the first message, the speaker is asking when the work might finish. The rewrite keeps that distinction. The other two leave out repeated subjects where the meaning is already clear.

### Notices and professional writing

| Before | With BanglaBolo Skill |
| :--- | :--- |
| আবেদন গ্রহণ প্রক্রিয়া এখনো শুরু হয়নি। আবেদন গ্রহণ শুরুর তারিখ পরবর্তীতে জানানো হবে। | আবেদন নেওয়া এখনো শুরু হয়নি। কবে থেকে আবেদন করা যাবে, তা পরে জানানো হবে। |
| আপনি যে সমস্যাটির সম্মুখীন হচ্ছেন, সেটি পুনরায় ঘটলে অনুগ্রহপূর্বক আমাদের অবগত করুন। | সমস্যাটা আবার হলে দয়া করে আমাদের জানাবেন। |
| ঢাকার অভ্যন্তরে ১,০০০ টাকা বা তার বেশি মূল্যের অর্ডারের ক্ষেত্রে বিনা মূল্যে ডেলিভারি সুবিধা প্রযোজ্য। | ঢাকার মধ্যে ১,০০০ টাকা বা তার বেশি মূল্যের অর্ডারে ডেলিভারি চার্জ লাগবে না। |
| সফটওয়্যারটি ইমেইলের খসড়া প্রস্তুত করে সংরক্ষণ করতে সক্ষম। ব্যবহারকারীর অনুমোদন ব্যতীত এটি ইমেইল প্রেরণ করে না। | সফটওয়্যারটা ইমেইল লিখে ড্রাফট হিসেবে সেভ করে রাখতে পারে। ব্যবহারকারী অনুমতি না দিলে ইমেইল পাঠায় না। |

A public notice, customer reply and technical description need different registers. For software users, familiar terms such as ড্রাফট and সেভ can read more naturally than literal Bengali equivalents. Prices, conditions and permissions must survive the rewrite.

### Banglish and already natural text

| Before | With BanglaBolo Skill |
| :--- | :--- |
| kalke ashbo kina ekhono sure na, raat e janabo. | কালকে আসব কি না এখনো শিওর না, রাতে জানাব। |
| আজকে একটু দেরি হবে। বাসায় পৌঁছে জানাব। | আজকে একটু দেরি হবে। বাসায় পৌঁছে জানাব। |

The second example needs no editing. BanglaBolo should preserve text that already sounds natural.

*These are skill-guided examples, including maintainer feedback. They illustrate the intended behavior; they are not scores from a controlled comparison of model outputs.*

## What it covers

| Capability | Behavior |
| --- | --- |
| Natural sentence structure | Rebuild translated clauses around the speaker's intent rather than replacing isolated words. |
| Language and register | Match casual conversation, professional communication, notices, technical text, news or fiction. |
| Banglish | Convert Roman-script Bengali into Bengali script while retaining English terms where appropriate. |
| Meaning preservation | Keep dates, prices, conditions, uncertainty, negation, permissions and tone intact. |
| Punctuation | Apply Bengali punctuation and Unicode rules; optionally run the supplied checker. |

## How it works

The agent writes the text using the skill's rules and examples.

1. Identify who is speaking, the intended reader, the context and the details that must stay intact.
2. Compose the message in the appropriate Bengali register. Reconstruct awkward clauses and choose verbs that sound natural in context.
3. Read the full result for conversational rhythm, verb agreement and translated sentence structure. Compare it with the source for changes in meaning.
4. Review punctuation and Unicode. Run the checker when execution is available, then return the requested text.

[SKILL.md](SKILL.md) covers routine tasks. The agent can open additional references when it needs help with a language question.

### Language and register

BanglaBolo defaults to contemporary Bangladeshi চলিত বাংলা. A message to a close friend may use আজকে, কাজটা or বলি নাই. A general notice can use আবেদন নেওয়া and জানানো হবে. Formal or specialist writing may still require আবেদন গ্রহণ or other precise terminology.

The skill preserves the relationship implied by তুই, তুমি and আপনি, including verb agreement. It does not force Dhaka-specific slang or a single regional form onto every sentence. A writing sample from the user takes priority when it establishes the intended voice.

### What changes in the sentence

| Translation-like pattern | More natural choice in the right context |
| --- | --- |
| আবেদন গ্রহণ প্রক্রিয়া শুরু | আবেদন নেওয়া শুরু |
| কাজটি সম্পন্ন করা | কাজটা শেষ করা |
| অবগত করা হবে | জানানো হবে |
| প্রেরণ করা | পাঠানো |
| ইমেইলের খসড়া প্রস্তুত করে সংরক্ষণ করা | ইমেইল লিখে ড্রাফট হিসেবে সেভ করে রাখা (software) |

These are examples, not a dictionary of mandatory replacements. The correct verb depends on the reader, the sentence and its meaning. Sometimes the entire clause needs to be rewritten, and sometimes the original wording should remain.

See [structural examples](references/natural-bangla.md), [chat expressions](references/chat-expressions.md) and [regional usage](references/region-usage.md).

### What must stay unchanged

The skill checks actors and referents, names, numbers, dates, attribution, conditions, permissions, negation, modality, tense and the speaker's intended level of politeness. An uncertain finish time must not become a promised deadline; a request must not become an order.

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

The maintainer reports a natural-writing score of 95/100. See [benchmark notes](docs/BENCHMARK.md) for its current evidence and limitations. The checker tests measure punctuation and Unicode handling; they are separate from the writing score. See the [test runs](https://github.com/mdanikhasan-me/BanglaBolo/actions/workflows/checker.yml).

## Repository structure

| Path | Contents |
| --- | --- |
| [`SKILL.md`](SKILL.md) | Core writing instructions |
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

- [Browser punctuation checker](https://mdanikhasan-me.github.io/BanglaBolo/bangla-punctuation-checker/) — checks mechanical punctuation, Unicode and spacing locally without sending text to a server.
- [20-case evaluation challenge](https://mdanikhasan-me.github.io/BanglaBolo/evaluation/challenge.json) — public writing prompts with meaning-preservation criteria, not independent scores.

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

BanglaBolo is maintained by [MD Anik Hasan](https://mdanikhasan.com/).

## License

Released under the [MIT License](LICENSE).