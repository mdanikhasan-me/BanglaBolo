# Writing evaluation

Version 1.0.1 was developed through reader feedback and same-session comparisons of different writing instructions. The maintainer preferred the new formal writing samples. This is qualitative feedback, not an independently measured improvement.

The earlier 95/100 claim is retired because the underlying evaluation protocol and results were not documented.

For a controlled comparison, use the same model, settings and prompts in separate sessions with and without the skill. Use unfamiliar prompts, save every output and have multiple Bangladeshi readers assess naturalness, meaning and register without knowing which condition produced each passage. The public [evaluation challenge](../website/evaluation/challenge.json) provides example test prompts.

The Python checker has 24 unit tests for punctuation and Unicode. It does not assess writing naturalness. See [test runs](https://github.com/mdanikhasan-me/BanglaBolo/actions/workflows/checker.yml).
