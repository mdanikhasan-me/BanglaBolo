# Writing evaluation

Version 1.0.1 and later updates were refined through reader feedback and same-session comparisons of writing instructions. The maintainer reviewed conversational and formal samples. This is qualitative feedback, not an independently measured benchmark.

The earlier 95/100 claim is retired because the underlying evaluation protocol and raw results were not published.

For a controlled comparison, use the same model, settings, and prompts in separate sessions with and without Bangla Humanizer. Use unfamiliar prompts, save every output, and have multiple Bangladeshi readers assess naturalness, meaning, and register without knowing which condition produced each passage. The public [evaluation challenge](../website/evaluation/challenge.json) provides 20 test prompts with explicit meaning-preservation checks.

The Python checker has 24 unit tests for punctuation and Unicode. It does not assess writing naturalness. See [test runs](https://github.com/mdanikhasan-me/bangla-humanizer/actions/workflows/checker.yml).
