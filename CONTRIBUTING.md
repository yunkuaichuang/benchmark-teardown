# Contributing

Thanks for helping improve benchmark-teardown.

## Ways to contribute

- **Examples**: new synthetic input → teardown pairs in `examples/`. Invented content only — never paste real users' posts, private drafts, or anything you do not have rights to share.
- **Prompt templates**: clearer generic templates in `prompts/`, keeping the `{{stats}}` / `{{post_text}}` / `{{posts_text}}` placeholders intact.
- **Method**: refinements to `docs/method.md` and `SKILL.md`, with a concrete before/after showing the improvement.
- **CLI**: bug fixes and small features in `cli.py`. Zero dependencies is a feature — standard library only.

## Ground rules

- No API keys, tokens, or credentials in code, examples, or issues. Keys come from environment variables only (see `.env.example`).
- Examples must be synthetic or clearly licensed, and labeled as such.
- Keep numbers honest: stats are computed locally; templates must not invite the model to invent metrics.
- Report prose stays plain: evidence per claim, no filler sections.

## Before you open a PR

```bash
python3 -m py_compile cli.py
```

```bash
python3 cli.py examples/sample-post.txt --dry-run
```

Both must pass. Describe what changed and, for method changes, show one example of the difference it makes.
