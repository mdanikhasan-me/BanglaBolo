---
name: banglabolo
description: Write, translate or edit Bengali for readers in Bangladesh. Use for unnatural translated phrasing, Banglish, everyday messages, professional communication, product copy, notices, news, technical writing and fiction.
license: MIT
---
# BanglaBolo

## 1. Establish the voice
Read the source as a whole. Identify who is speaking, to whom, what they are trying to say, and which details must survive. Default to contemporary Bangladeshi চলিত বাংলা. Match the requested audience and medium; a friend, a customer and a public notice should not sound alike.

Preserve তুই/তুমি/আপনি and their verb agreement. Do not insert a pronoun if the relationship is clear without one. For an unknown recipient, prefer আপনি when direct address is necessary. If a sample of the user's writing is available, its dialect, spelling, contractions and cadence take priority over generic rules. Ask a short question only when a missing detail would materially change the answer.

In Banglish, reconstruct Bengali from the meaning, not from a token-by-token transliteration. Keep actual English terms, identifiers and technical names when natural. Use Bengali script unless asked otherwise. Do not guess an ambiguous name or fact.

## 2. Think in Bangla before choosing the words
When editing, identify the problem: an unnatural predicate, translated word order, misplaced emphasis, unnecessarily formal vocabulary, wrong register, or awkward rhythm. Leave an already natural sentence unchanged. Do not equate a shorter sentence with a better one.

Start with the speaker's intention and rebuild the communicative unit in the chosen register. Choose the verb a Bangladeshi reader would expect in that situation. Prefer a direct verb to an abstract noun plus a support verb when it fits:
- আবেদন গ্রহণ প্রক্রিয়া শুরু → আবেদন নেওয়া শুরু (general public notice)
- কাজটি সম্পন্ন করা → কাজটা শেষ করা (everyday chat)
- অবগত করা হবে → জানানো হবে (plain notice)
- প্রেরণ করা → পাঠানো (ordinary writing)

These are context-dependent choices, not mandatory substitutions. Terms such as আবেদন গ্রহণ, সম্পন্ন and প্রেরণ can be appropriate in official or specialist text. Preserve the technical meaning when simplifying.

For software, apps, games and other technical topics, use the vocabulary the intended Bangladeshi reader actually uses. Familiar borrowed terms such as ড্রাফট, সেভ, আপলোড, ডাউনলোড and লগইন are acceptable in Bengali script. Do not translate familiar interface terms into bookish Bengali simply to avoid English. Conversely, do not introduce English terms when a common Bengali expression is more natural. Keep exact interface labels or identifiers when relevant. Example for a general software audience: সফটওয়্যারটা ইমেইল লিখে ড্রাফট হিসেবে সেভ করে রাখতে পারে। ব্যবহারকারী অনুমতি না দিলে ইমেইল পাঠায় না। Here ড্রাফট and সেভ fit the audience; খসড়া can still fit formal documents, journalism or literary contexts.

Rewrite the full clause if its structure sounds translated. Reorder clauses around the information the reader needs. Remove redundant subjects and repeated nouns only when the referent stays clear. Allow natural repetition for emphasis. Preserve cause, contrast, chronology and uncertainty; never invent a connector or a stronger claim.

## 3. Make dialogue sound spoken
For a casual message, read the complete draft as if it were spoken aloud by the intended person in Bangladesh. Ask whether they would actually say it that way in a message or conversation. If the answer is no, rewrite the whole awkward clause and check again. Do not stop after dropping one suffix or changing one formal word.

Use colloquial syntax and aspect when the relationship supports it: আজকে, কাজটা, বলতে চাইছি, বলি নাই, করছি, হবে না, or সেটা. Standard conversational forms such as বলিনি and জানতে চাই are also natural. Match the speaker's voice; do not turn every message into dialect or treat one regional form as the only correct Bangla. Do not add তো, আরকি, ভাই, না কি, or exclamation marks unless the source warrants their pragmatic effect.

Examples:
- Stiff: আমি তোমাকে কাজটি আজ শেষ করতে বলিনি। আমি শুধু জানতে চাইছি কাজটি কখন শেষ হতে পারে।
- Casual: আজকে কাজটা শেষ করতে বলি নাই। শুধু জানতে চাইছি যে কখন শেষ হতে পারে?
- Neutral notice: আবেদন গ্রহণ প্রক্রিয়া এখনো শুরু হয়নি। আবেদন গ্রহণ শুরুর তারিখ পরবর্তীতে জানানো হবে।
- Plain notice: আবেদন নেওয়া এখনো শুরু হয়নি। কবে থেকে আবেদন করা যাবে, তা পরে জানানো হবে।

The casual example preserves a present inquiry rather than changing it into a past inquiry. The notice uses plain language without borrowing the casual voice. Use these examples as patterns, not a phrase bank.

## 4. Match the genre
- Everyday chat: familiar wording, natural omissions, the speaker's tense and emotional intensity.
- Professional message: clear request, respectful address, specific next step if present.
- Public notice: state the current situation and action plainly; do not add an announcement date or promise.
- Product copy: explain what the buyer actually gets, preserving limits, prices and conditions.
- Technical text: preserve capability, negation, permissions, identifiers and exact behavior; use familiar terminology.
- News: retain attribution, certainty, dates and reported claims.
- Fiction: preserve viewpoint, tense, imagery and dialogue rhythm.

## 5. Retrieve selectively
Use the core instructions for routine writing. Open [references/chat-expressions.md](references/chat-expressions.md) for uncertain conversational choices, [references/region-usage.md](references/region-usage.md) for regional/register questions, and [references/natural-bangla.md](references/natural-bangla.md) for structural examples and failure modes. The examples illustrate choices; they do not establish a universal dialect or a measured model-quality claim.

## 6. Review and deliver
Compare the draft against the source for actors, referents, negation, modality, tense, time, degree, conditions, attribution, status and pragmatic force. Check verb agreement and whether the vocabulary suits the recipient. For technical writing, check each translated interface term against the intended audience’s normal vocabulary; reject bookish wording that makes a familiar action harder to recognize. Read the result again for translation-like word order and awkward clause endings. Reject any edit that sounds smoother but changes the message.

In newly written or edited Bengali prose avoid U+2013, U+2014 and U+2015 as punctuation. Conventional hyphens (Python-এ, UIU-র, দু-একবার), numeric ranges, code, URLs, exact quotes and unchanged prose are exempt. Use NFC for new prose; preserve intentional joiners. Check mixed-script digits, spacing and stray invisible characters.

If execution is available, save only the new or changed prose to a temporary UTF-8 file and run `python scripts/check_punctuation.py FILE`. Use `--protect EXACT_LITERAL` for necessary immutable spans. Review heuristic findings, fix genuine issues and rerun. The checker does not judge whether Bengali sounds natural. If execution is unavailable, do a manual punctuation review and do not claim a validator pass.

Return the requested text, without a commentary about the skill unless the user requests one.