# Health Research Writing

**A writing skill for Claude Code and Codex** · [12 practical lessons](references/workshop.md) · [Skill instructions](SKILL.md)

Turn a research question into an analysis plan, draft a manuscript from verified results, or prepare a point-by-point response to reviewers.

## Acknowledgements and license

Adapted from [Scientific Writing for Health Research](https://ehsanx.github.io/Scientific-Writing-for-Health-Research/) by **Ehsan Karim, Dahn Jeong and Fardowsa Yusuf** (Karim ME, Jeong D, Yusuf F, 2021, University of British Columbia). The original and this adaptation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Syed Toukir Ahmed Noor maintains this independent adaptation. It reorganizes the lessons into agent instructions and adds checks and fictional examples. No endorsement is implied.

The skill condenses all twelve chapters. Follow the workshop links for the full examples, videos and references. Third-party media are not bundled. When sharing or adapting, retain attribution, link to the license and identify changes.

## Install

Run the command for your tool from the project root. Git is required for cloning. The skill itself uses Markdown and needs no API key or additional packages.

**[Claude Code](https://code.claude.com/docs/en/skills)**

```sh
git clone https://github.com/toukir86/health-research-writing.git .claude/skills/health-research-writing
```

**[Codex](https://developers.openai.com/codex/skills/)**

```sh
git clone https://github.com/toukir86/health-research-writing.git .agents/skills/health-research-writing
```

Alternatively, [download the source ZIP](https://github.com/toukir86/health-research-writing/archive/refs/heads/main.zip), extract it and rename the folder to `health-research-writing` under the corresponding skills directory. SKILL.md should sit directly inside that folder. Start a fresh session in the project.

## Try it with fictional data

> /health-research-writing Rewrite “Exposure doubled risk” for a cross-sectional study with an adjusted odds ratio of 2.0 (95% CI 0.9–4.4).

A good answer describes adjusted odds, notes that the interval includes 1 and avoids claiming causation or a doubling of risk.

> $health-research-writing Draft a reviewer response about missing data. We plan multiple imputation but have not run it.

The response should label the analysis as planned and leave results and manuscript locations unconfirmed.

## Before sharing a manuscript

Use de-identified material and check institutional and journal policies. Verify citations, estimates and declarations yourself. The writing guide is a teaching resource, not evidence for a study's empirical claims.
