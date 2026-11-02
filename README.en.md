<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-trace--to--practice-6F42C1?style=flat-square" alt="Agent Skill">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/License-MIT-2EA44F?style=flat-square" alt="MIT License">
  <img src="https://img.shields.io/badge/tests-27%20passed-2EA44F?style=flat-square" alt="27 tests passed">
  <img src="https://img.shields.io/badge/Indexer-offline-0F766E?style=flat-square" alt="Indexer offline">
  <a href="https://linux.do/"><img src="https://img.shields.io/badge/LINUX-DO-FFB003.svg?logo=data:image/svg%2bxml;base64,DQo8c3ZnIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgd2lkdGg9IjEwMCIgaGVpZ2h0PSIxMDAiPjxwYXRoIGQ9Ik00Ni44Mi0uMDU1aDYuMjVxMjMuOTY5IDIuMDYyIDM4IDIxLjQyNmM1LjI1OCA3LjY3NiA4LjIxNSAxNi4xNTYgOC44NzUgMjUuNDV2Ni4yNXEtMi4wNjQgMjMuOTY4LTIxLjQzIDM4LTExLjUxMiA3Ljg4NS0yNS40NDUgOC44NzRoLTYuMjVxLTIzLjk3LTIuMDY0LTM4LjAwNC0yMS40M1EuOTcxIDY3LjA1Ni0uMDU0IDUzLjE4di02LjQ3M0MxLjM2MiAzMC43ODEgOC41MDMgMTguMTQ4IDIxLjM3IDguODE3IDI5LjA0NyAzLjU2MiAzNy41MjcuNjA0IDQ2LjgyMS0uMDU2IiBzdHlsZT0ic3Ryb2tlOm5vbmU7ZmlsbC1ydWxlOmV2ZW5vZGQ7ZmlsbDojZWNlY2VjO2ZpbGwtb3BhY2l0eToxIi8+PHBhdGggZD0iTTQ3LjI2NiAyLjk1N3EyMi41My0uNjUgMzcuNzc3IDE1LjczOGE0OS43IDQ5LjcgMCAwIDEgNi44NjcgMTAuMTU3cS00MS45NjQuMjIyLTgzLjkzIDAgOS43NS0xOC42MTYgMzAuMDI0LTI0LjM4N2E2MSA2MSAwIDAgMSA5LjI2Mi0xLjUwOCIgc3R5bGU9InN0cm9rZTpub25lO2ZpbGwtcnVsZTpldmVub2RkO2ZpbGw6IzE5MTkxOTtmaWxsLW9wYWNpdHk6MSIvPjxwYXRoIGQ9Ik03Ljk4IDcwLjkyNmMyNy45NzctLjAzNSA1NS45NTQgMCA4My45My4xMTNRODMuNDI2IDg3LjQ3MyA2Ni4xMyA5NC4wODZxLTE4LjgxIDYuNTQ0LTM2LjgzMi0xLjg5OC0xNC4yMDMtNy4wOS0yMS4zMTctMjEuMjYyIiBzdHlsZT0ic3Ryb2tlOm5vbmU7ZmlsbC1ydWxlOmV2ZW5vZGQ7ZmlsbDojZjlhZjAwO2ZpbGwtb3BhY2l0eToxIi8+PC9zdmc+" alt="LINUX DO community"></a>
</p>

<p align="center">
  <img src="assets/readme/cover.jpg" alt="Trace to Practice · Conversation distillation project cover" width="1280">
</p>

<h1 align="center">Trace to Practice</h1>

<p align="center"><strong>Turn task histories into evidence-backed workflow improvements.</strong></p>

<p align="center">Evidence first · Offline indexing · Missing feedback stays unknown</p>

<p align="center">
  <a href="#sponsor"><img src="assets/readme/fastai-sponsor-en.png" alt="FastAI model sponsor" width="180" height="28" align="middle"></a>
  <a href="#support"><img src="https://img.shields.io/badge/WeChat-Support_this_project-07C160?style=for-the-badge&logo=wechat&logoColor=white" alt="Support this project via WeChat" height="28" align="middle"></a>
</p>

Trace to Practice is an Agent Skill for reviewing AI coding-assistant task histories. It first creates an evidence index, then supports deeper analysis where needed, and turns useful findings into agent rules, project documentation, reusable skills, persistent memory, or suggestions for working with AI.

Use it for periodic retrospectives or recurring collaboration problems. The default workflow uses local scripts for mechanical indexing, a cost-effective model for organization and initial scoring, and a high-reasoning model for deeper distillation. Confirm cost suitability before bulk review and capability suitability before distillation; reuse explicit choices already made. A user-approved small review can stay with one model without a new chat.

This is the English project overview. The current SKILL.md and detailed reference documents are primarily in Chinese; this README does not imply that every bundled document has been translated.

> **Sponsor:** [FastAI](https://www.fastaitoken.com/register?aff=BF9KNKFHX725&promo=WSSFK&utm=trace-to-practice) sponsors model access for this project. It offers an AI model gateway for models including DeepSeek, GLM, Kimi, GPT, and Claude, and advertises US$3 in trial credit on registration. Check the provider's website for current offers, model availability, and service terms. The author receives referral compensation when you register or purchase through this link, helping fund maintenance. Sponsorship does not influence the skill's behavior, analysis, or recommendations. [Sponsor details ↓](#sponsor)

## Why use it?

Retrospectives can become convincing summaries without reliable evidence: success gets credited to a method, failure gets blamed on a model, silence gets counted as approval, and new requirements get counted as rework.

Trace to Practice uses a more verifiable process:

1. **Preserve evidence first.** Findings point back to source files, threads, turns, messages, and excerpts.
2. **Organize before analyzing.** Task cards and task chains reduce repeated reading. Deeper review returns to disputed or high-impact evidence.
3. **Attribute before scoring.** Separate agent omissions, changed requirements, environmental failures, and insufficient evidence.
4. **Apply changes within authorization.** Read-only review, project edits, publication, and cross-provider actions have separate authorization boundaries.

## Quick start

### Install as a skill

Install the entire repository directory, including references, scripts, examples, and optional templates, rather than copying only SKILL.md. Use templates only when needed.

According to the [current Codex documentation](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills), personal skills belong in `~/.agents/skills/`. Copy or link this repository to `~/.agents/skills/trace-to-practice/`, with SKILL.md directly inside that folder. On Windows, use the corresponding .agents/skills/trace-to-practice folder under your user profile.

Other clients or existing installations may use different locations. Follow the client’s supported skill mechanism. Codex supports symlinked skill folders and detects changes; if a new skill does not appear, follow the client’s refresh or restart instructions.

### Install a release

Download `trace-to-practice-v1.2.0.zip` from the [v1.2.0 release](https://github.com/wssfk12138/trace-to-practice/releases/tag/v1.2.0). Extract its `trace-to-practice` folder into `~/.agents/skills/`. The resulting path must be `~/.agents/skills/trace-to-practice/SKILL.md`, without an extra version directory. On Windows, use `%USERPROFILE%/.agents/skills/trace-to-practice/`. Preserve local customizations before updating and avoid duplicate installations with the same skill name.

This is a standalone skill ZIP with its references and scripts, usable without approval in the OpenAI plugin directory. Invoke `$trace-to-practice` in Codex after installation; refresh or restart if your client does not detect it.

### Generate your first index

```bash
git clone https://github.com/wssfk12138/trace-to-practice.git
cd trace-to-practice
python scripts/build_index.py --input examples/snapshots --out ./run/example
```

The example contains fictional data only. A successful run produces task-candidates.jsonl, quality.json, index.md, and manifest.json. The output directory must not already exist.

### Invoke the skill

```text
Use $trace-to-practice to review the past two weeks of tasks in the specified projects.
First build an evidence index and classify user feedback. Distinguish unmet
original requirements from new requests, and reuse unchanged material from
the previous review. Provide read-only recommendations first; apply changes
only within existing authorization. End with suggestions for my working habits.
```

## Model roles and cost control

1. **Local scripts** extract candidates, hashes, and evidence locations without model calls.
2. **A cost-effective model** merges task chains, classifies feedback, attributes outcomes, and proposes scores. Check a small representative batch before scaling up; correct systematic errors first.
3. **A high-reasoning model** checks the handoff and pivotal judgments, samples original sources independently, then designs workflow improvements without routinely rereading every source.
4. **Authorized implementation** updates existing authoritative files, verifies changes, and presents working-habit suggestions.

If a stage choice is missing, confirm it before that stage starts. Users may preselect both models or explicitly accept one model for both stages. The skill does not demand proof of model rankings, bind a brand, silently call another provider, or create chats. It defines a workflow and handoff contract, not an automatic model router or a measured savings guarantee. See [model stages and confirmation](references/model-stages.md).

A stage choice must be traceable to the user's actual answer. A submitted question, preselected option, timeout, or the assistant's own statement that approval was received does not grant authorization. Without an answer, stop at the approved scope and end the turn. Per-task attribution and initial scoring can be delivered as organization; cross-task patterns, rule choices, and concrete changes belong to the deeper stage.

## Input format

The indexer reads *.json snapshots directly inside one directory. It does not scan recursively or read private databases from ChatGPT, Claude, Codex, or other platforms. Each snapshot follows an explicit thread / turns / items structure:

```json
{
  "thread": { "id": "example-thread", "title": "Example" },
  "captured_at": "2026-01-03T12:00:00+00:00",
  "page": { "hasMore": false },
  "turns": [{
    "id": "example-turn",
    "startedAt": "2026-01-02T10:00:00+00:00",
    "completedAt": "2026-01-02T11:00:00+00:00",
    "items": [
      { "id": "u1", "type": "userMessage", "content": [{ "type": "text", "text": "Build an index" }] },
      { "id": "a1", "type": "agentMessage", "phase": "final_answer", "text": "Index created" }
    ]
  }]
}
```

See the [scoring and evidence reference](references/scoring-and-evidence.md) for the full contract, and [the fictional example snapshot](examples/snapshots/example-thread.json) for a runnable input.

Time windows use the half-open interval [start, end): a turn ending exactly at the window start is excluded. Omit both --start and --end to process all snapshots. Supplied ISO timestamps must include a time zone.

```bash
python scripts/build_index.py \
  --input ./snapshots \
  --out ./run/index-2026-01 \
  --start 2026-01-01T00:00:00+08:00 \
  --end 2026-02-01T00:00:00+08:00
```

Filtering uses turn intervals, not precise per-message timestamps. Other platforms' raw logs need an adapter that preserves message roles, final-response markers, and time semantics. This project does not automatically recognize every export format.

## Workflow

![Workflow diagram in Chinese: scope, local indexing, evidence organization, review and distillation, authorized implementation, verification and reuse](assets/readme/workflow-zh.png)

[View full-size diagram (Chinese)](assets/readme/workflow-zh.png). Follow steps 01–06: left to right on the top row, then right to left on the bottom row. The table below describes the stages in English.

| Stage | Actions | Deliverables |
|---|---|---|
| 1. Set the scope | Establish time range, projects, sources, time zone, and authorization | Run manifest and coverage notes |
| 2. Organize at low cost | Read metadata, user requests, final responses, and subsequent feedback | Candidate cards, task chains, and evidence index |
| 3. Analyze selectively | Review the handoff and pivotal evidence, sample sources independently, then compare cases and disputes | Review record, attribution, confidence, and recommendations |
| 4. Apply and verify | Make authorized changes at the smallest appropriate scope and verify them | Change record, verification results, and rollback points |

Findings belong in one of five places: global AGENTS.md rules, project conventions, reusable skills, persistent memory, or suggestions for user working habits. Prefer an existing authoritative location over maintaining duplicate rules.

### Using the findings afterward

Check original requirements, effective changes, and delivery coverage first; inspect relevant artifacts only when the conclusion depends on them. Distinguish confirmed defects, explicit preferences, environment limits, and hypotheses. Lead with the most useful actions, their next-use conditions, entry points, and verification methods, without a fixed quota.

For implementation, inspect existing rules and memory entry points and present concrete changes. Apply already-authorized changes; ask once about the remaining scope. Extend an existing setup, or start with one private memory page or a project-rule patch. A report-only result is valid. Plain Markdown is enough; Obsidian, databases, and background services are not required.

- [Practice integration guide](references/practice-integration.md): choose a destination, connect retrieval, maintain, and withdraw entries.
- [Three fictional cases](examples/practice-cases.md): start small, merge an existing setup, and correct stale knowledge.
- Optional templates: [memory entry](assets/templates/memory-entry.md), [private index](assets/templates/memory-index.md), and [project entry point](assets/templates/project-index.md). Select only what is useful.

```text
Use $trace-to-practice to apply findings already reviewed in the previous report.
Inspect existing rules and memory entry points, then show concrete changes and
how the next task would use them. For now, remain read-only; do not edit files
or repeat the historical analysis.
```

Writing files, verifying host discovery, and observing correct behavior in later tasks are separate levels of evidence. Custom filenames do not automatically enable retrieval. Unobserved outcomes remain unverified; the fictional cases are teaching examples, not product efficacy data. Detailed guides and templates are primarily in Chinese.

This section and the installation above describe the v1.2.0 source and prepared release package. It includes the practice guide, templates, fictional cases, pre-analysis review, and explicit stage-authorization waits. The release link above becomes available after publication.

## Index outputs

| File | Contents | Intended use |
|---|---|---|
| task-candidates.jsonl | Candidate cards with requests, delivery, subsequent feedback, and evidence references | Human or model review |
| index.md | Compact card index | Navigation and selecting evidence to revisit |
| quality.json | Counts for duplicates, missing IDs, open turns, truncation, and question-shaped responses | Understanding coverage, not measuring task quality |
| manifest.json | Source SHA-256 hashes, time window, configuration, and output hashes | Reproducing and checking a run |

Each message marked as a final response produces a candidate card, even if it is only a clarification question. A turn without a final response retains a card with no delivery. These are candidates, not automatically distinct tasks.

Missing or tied turn start times leave cross-turn feedback associations unknown. The feedback_order_basis field records the basis used; within-turn feedback can still follow item order. Duplicate snapshots of an open turn with different capture times cause an explicit conflict, requiring one input snapshot with a clear cutoff.

Every generated score is null and every card starts as unreviewed. The script performs mechanical indexing, not semantic scoring. It does not calculate satisfaction rates or cost savings.

## Scoring is not a satisfaction metric

Scores are an ordinal review aid, not a precise measurement:

| Score | When to use it |
|---|---|
| +2 | Explicit acceptance of the first delivery, supported by evidence from the relevant real usage path |
| +1 | Explicit acceptance or stage approval with limited verification |
| 0 | Explicit mixed feedback; the result is not fully accepted |
| -1 | Evidence of an omission or violation of a previously known requirement |
| -2 | The same known requirement remains unmet after repeated corrections |
| null | No feedback, ambiguous feedback, a new task, or insufficient evidence |

“Start implementing the plan” approves the planning stage, not the implementation. New requirements can inform process improvements without becoming negative scores. A successful recovery does not erase earlier failures.

See the [scoring and evidence reference](references/scoring-and-evidence.md) for attribution and feedback classification details.

## Privacy and boundaries

> [!IMPORTANT]
> Index outputs contain conversation excerpts and source references. Treat them as private data. Do not commit run/, real snapshots, or reports containing personal information to a public repository.
>
> “Offline” describes the Python indexer only. When you ask a model to read and analyze material through the skill, that content enters the current client's and selected model's processing flow. Cloud transmission and retention depend on the client and provider. Limit the scope and redact sensitive content as needed.

- **Local indexing.** The script does not fetch platform histories, access the network, call models, or read account configuration.
- **Relative paths by default.** Sources are recorded as snapshot filenames. Use --path-mode absolute only when you explicitly need local absolute references.
- **Context is separate from user goals.** Recognized AGENTS.md instructions and environment wrappers go into context_messages rather than requests.
- **Questions remain review candidates.** A message marked as final may be a clarification. delivery_looks_like_question is a review hint, not a completion decision.
- **Extraction is not a conclusion.** Exports may truncate messages or omit tool traces. The quality report discloses limits; important findings need original evidence.
- **Authorized changes only.** Recommendations do not automatically authorize edits to rules, project files, or settings.

The published data-handling policy is the [Privacy Policy](PRIVACY.md).

## Compatibility

| Item | Requirement or scope |
|---|---|
| Python | 3.10 or later; standard library only |
| Client | A host supporting the Agent Skills directory format; installation and tool capabilities vary |
| Input | Explicit thread / turns / items JSON snapshots |
| Verified tests | 27 tests passed on Python 3.10.20, 3.11.4, 3.12.13, and 3.13.14 |
| Network | The indexer does not connect to the network |
| Models | The indexer does not call a model |

## Repository layout

```text
trace-to-practice/
├── SKILL.md                         # Scope and four-stage workflow
├── references/                      # Scoring, model roles, coverage, and practice guidance
├── scripts/build_index.py           # Offline indexer
├── tests/test_build_index.py         # Synthetic regression tests
├── examples/snapshots/               # Fictional input example
├── examples/practice-cases.md        # Three fictional implementation cases
├── agents/openai.yaml               # Client display metadata
├── .github/workflows/test.yml        # Python 3.10–3.13 CI
├── assets/readme/                    # Sponsor assets and attribution
├── assets/templates/                 # Optional memory and project templates
├── LICENSE
├── README.en.md                      # English overview
└── README.md                         # Chinese overview
```

## Development and testing

```bash
python -B -m unittest discover -s tests -v
```

When changing the indexer or input contract, cover:

- Both half-open time-window boundaries.
- Conflicting records with the same ID, before writing output.
- Missing IDs, missing times, and open turns.
- Separation of injected context from actual requests.
- Source hashes and message references after excerpt truncation.
- Invalid titles, text blocks, and fields failing before output-directory creation.
- Open-turn capture-time conflicts independent of filename ordering.
- Unknown cross-turn ordering while preserving valid within-turn feedback.
- Explicit counts for ignored non-text blocks.

Disk I/O failures can still leave incomplete output. Only a manifest.json with status=complete indicates that all artifacts were written.

GitHub Actions is configured to run the same test suite and fictional example. Its first hosted run happens after the repository is pushed; local test results are not a claim that hosted CI has already run.

## Contributing

Issues, documentation improvements, adapters, and test cases are welcome. Before submitting:

1. Use fictional material or material you are authorized to share.
2. Do not include real private conversations, accounts, credentials, or personal machine paths.
3. Add focused tests for new behavior.
4. Describe the input, expected result, and actual verification scope in the pull request.

For a new export format, explain field meanings and preserve information about truncation, pagination, and timestamp precision.

## References and acknowledgments

The design draws on [Claudeception](https://github.com/blader/Claudeception) for its emphasis on reusable experience and precise triggers, and [conversation-distiller](https://github.com/CS-Faith/conversation-distiller) for structured knowledge and indexing. The code and documentation were independently written; these projects' source code was not copied. Their effectiveness and savings claims have not been reproduced here.

## License

Original code and documentation are licensed under [MIT](LICENSE). Third-party names, trademarks, icons, and badges remain the property of their respective rights holders; the project license does not grant rights to those brands. See the [asset attribution notes](assets/readme/ATTRIBUTION.md), currently in Chinese, for sources and scope.

<a id="sponsor"></a>
## Sponsor

<h3><img src="assets/readme/fastai-icon.png" alt="FastAI icon" height="34" align="middle"> FastAI · Model sponsor</h3>

[FastAI](https://www.fastaitoken.com/register?aff=BF9KNKFHX725&promo=WSSFK&utm=trace-to-practice) provides an AI model gateway with models including DeepSeek, GLM, Kimi, GPT, and Claude, plus image and video generation. The provider describes its Chinese-model groups as self-hosted deployments and advertises US$3 in trial credit on registration. Consult FastAI for current plans, available models, offers, and service details.

The author receives referral compensation when you register or purchase through the links above. This supports project maintenance. Sponsorship does not influence skill behavior, analysis, or recommendations, and does not constitute an endorsement of service quality.

<p align="center">
  <a href="https://www.fastaitoken.com/register?aff=BF9KNKFHX725&amp;promo=WSSFK&amp;utm=trace-to-practice">
    <img src="https://img.shields.io/badge/FastAI-Register_and_try-4F7CFF?style=for-the-badge" alt="Register with FastAI">
  </a>
</p>

<a id="support"></a>
## Support this project

If this skill saves you time reviewing task histories, you can support the author through WeChat. Contributions are voluntary and do not purchase services, feature priority, or custom development commitments.

<p align="center">
  <img src="assets/readme/wechat-sponsor-qr.png" alt="Author's WeChat support QR code" width="320">
</p>

Thank you to everyone who reports issues, adds tests, shares practical experience, or supports development.
