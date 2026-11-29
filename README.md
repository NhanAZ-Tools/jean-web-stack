# jean-web-stack

`jean-web-stack` is a portable Agent Skill that records Jean's preferred web stack and
helps coding agents choose technologies consistently. It is a concise policy and
router. It points to official, task-specific guidance instead of copying technology
tutorials into the skill.

## Development philosophy

- Inspect the project's dependencies and architecture before making technology decisions.
- Keep existing architecture during maintenance. Make migrations only when requested.
- Prefer the listed stack for new applications. Add another technology only for a
  concrete technical reason.
- Load only the official skill or documentation needed for the current task.
- Reuse existing components and design tokens. Keep the UI responsive and accessible.

## Preferred stack

| Area | Preferred technology |
| --- | --- |
| Web framework | Next.js |
| UI components | shadcn/ui |
| Styling | Tailwind CSS |
| Backend and database | Convex for suitable new projects |
| Relational alternative | PostgreSQL with Next.js, using Neon as the preferred serverless provider |
| Authentication | Better Auth |
| Authentication components | Better Auth UI from its shadcn registry |
| Transactional email | Resend |
| Domains and DNS | Cloudflare |
| CAPTCHA and bot protection | Cloudflare Turnstile |

Convex recommends Convex Auth for new Convex applications and notes fit gaps with
Better Auth. Better Auth also documents an integration with Convex. The skill keeps
Better Auth as Jean's preference and requires agents to surface this tradeoff before
choosing an implementation.

## Installation

Install the skill from the repository with the official `skills` CLI. Run this from
the target project and select the agent environment you use.

```sh
npx skills add NhanAZ-Tools/jean-web-stack --skill jean-web-stack
```

To target Codex directly, add `--agent codex`.

```sh
npx skills add NhanAZ-Tools/jean-web-stack --skill jean-web-stack --agent codex
```

The `skills` CLI currently requires Node.js 22.20 or later. See the
[installation and supported agent reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
for current requirements and agent names. The Agent Skills specification defines the
skill format, not a universal installer or runtime behavior.

## Usage

In Codex, invoke the skill with `$jean-web-stack`. Other agent environments may use
different invocation controls.

```text
$jean-web-stack Create a new Next.js app with a suitable backend. Check current
official guidance before choosing.
$jean-web-stack Review this app's stack and recommend any changes without migrating
its existing backend.
```

For technology-specific implementation, see the
[official skill and documentation map](references/official-integrations.md). It lists
verified sources, task-specific skill installation commands, compatibility notes, and
representative routing checks.

## Official skill integrations

The skill prioritizes guidance maintained by shadcn/ui, Convex, Neon, Better Auth,
Resend, Cloudflare, and the Better Auth UI project. Check which official skills the
active agent already has. Install only a task-relevant skill when authorized. If a
skill is missing or the runtime cannot invoke it, use the linked official documentation.

## Supported agent environments

The Agent Skills format is portable across compatible agents. The `skills` CLI
currently lists Codex, Claude Code, Cursor, GitHub Copilot, Gemini CLI, and many other
agents. The available agent list and installation paths can change. A compatible
runtime must load `SKILL.md` for the skill to affect its behavior.

## Repository structure

```text
SKILL.md
agents/openai.yaml
README.md
references/official-integrations.md
scripts/validate.py
.github/workflows/validate.yml
.markdownlint-cli2.jsonc
```

The preferred stack is credited to Jean from BedrockNexus on November 29, 2026.
