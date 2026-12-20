# benchmark-teardown

Teardown viral posts and accounts into reusable structure — audience, core value, topic angle, structure, headline formula, and transferable next steps, with evidence for every claim.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Topics: `ai-writing` `content-creation` `creator-tools` `llm` `agent-skill`

## Demo

Input (a post you saved as plain text):

```text
Title: I stopped posting every day. My reach doubled in 30 days.
Body: For six months I posted daily and burned out... [full text in examples/]
```

Output (excerpt):

```markdown
## Overall judgment
The post sells permission to slow down, backed by a before/after number.
Evidence: title pairs a stopped habit with a doubled result.

## Headline formula
I stopped <habit>. <metric> <direction> in <time window>.
- Hooks: identity + result-first. Fails when the body cannot show the metric.
```

See [`examples/`](examples/) for a full input → output pair (synthetic, no real user content).

## Quick start

Zero dependencies. Python 3.9+. Bring your own API key (any OpenAI-compatible endpoint).

```bash
git clone https://github.com/yunkuaichuang/benchmark-teardown.git
```

```bash
cd benchmark-teardown
```

```bash
cp .env.example .env   # then fill in your own key, or export the variables
```

```bash
export LLM_API_KEY="your-key-here"
```

```bash
python3 cli.py examples/sample-post.txt --mode post
```

Offline check (no key, no network — prints the assembled prompt and local stats):

```bash
python3 cli.py examples/sample-post.txt --dry-run
```

Account mode takes a folder of `.txt` posts (one file per post):

```bash
python3 cli.py path/to/posts/ --mode account
```

## Method

1. **Numbers from rules, judgment from the model.** Counts, medians, ratios and lengths are computed locally; the model never invents a number.
2. **Every claim carries evidence.** A judgment must point to a title, a line, or a data row — otherwise it is deleted.
3. **Audience before topic.** Who is this for, what moment triggers the click, what do they already know, what can they do after reading?
4. **One primary core value.** Cognitive gain, decision basis, executable action, emotional relief, or identity — pick one lead, demote the rest. Check promise vs. delivery.
5. **Headline formula, four parts.** Fill-in template with typed slots, hook mix, when it applies, when it fails.
6. **Teardown must produce reusable assets.** Structure skeleton, opening/closing patterns, and three transfer topics each with a solution pack (audience, promise, headline, skeleton, materials, differentiation, kill criteria).
7. **Name what does not transfer.** Account weight, exclusive sources, credentials — list them so nobody copies blindly.
8. **No data, no section.** The template is a ceiling, not a checklist. Unsupported sections are removed, not filled with filler.

Full write-up: [`docs/method.md`](docs/method.md)

## Examples

- [`examples/sample-post.txt`](examples/sample-post.txt) — synthetic input post
- [`examples/sample-teardown.md`](examples/sample-teardown.md) — corresponding teardown

## Use as an Agent Skill

Load [`SKILL.md`](SKILL.md) into your agent's skill directory (or paste it as system instructions). It defines triggers, workflow, report structure, and quality gates. Prompt templates live in [`prompts/`](prompts/).

## Hosted version

Want this inside a full creator workbench — topics, angles, drafts, and review in one flow, with your accounts and history kept together? See [Yunkuaichuang](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=benchmark-teardown).

## Related projects

- [titleforge](https://github.com/yunkuaichuang/titleforge) — angle-first headline generator for creators
- [de-ai-tone](https://github.com/yunkuaichuang/de-ai-tone) — rewrite AI drafts into natural human voice, meaning preserved

## License / Contributing

AGPL-3.0 — see [LICENSE](LICENSE). Contributions welcome, see [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## 中文说明

benchmark-teardown 把爆款单篇和对标账号拆成可复用的结构：目标人群、核心价值、话题角度、结构骨架、标题公式（填空句+钩子+适用+失效）、带解法包的迁移选题。每条判断必须配证据（标题、原句或数据行），数字由本地规则统计、模型只做定性；没有数据支撑的节直接删，不留空话。

快速开始：零依赖，Python 3.9+，自带 API key（任意 OpenAI 兼容接口，key 只走环境变量 `LLM_API_KEY`）。

```bash
python3 cli.py examples/sample-post.txt --dry-run
```

```bash
python3 cli.py examples/sample-post.txt --mode post
```

也可把 [`SKILL.md`](SKILL.md) 加载为 Agent 技能使用。方法长文见 [`docs/method.md`](docs/method.md)，示例见 [`examples/`](examples/)（脱敏自造样本）。

想在完整创作工作台里用——话题、角度、稿件、复盘一条流：[云快创](https://yunkuaichuang.com?utm_source=github&utm_medium=readme&utm_campaign=benchmark-teardown)

同系列：[titleforge](https://github.com/yunkuaichuang/titleforge)（角度即标题）、[de-ai-tone](https://github.com/yunkuaichuang/de-ai-tone)（去 AI 味）。
