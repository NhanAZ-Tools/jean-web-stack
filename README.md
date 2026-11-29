# jean-web-stack

`jean-web-stack` is a portable Agent Skill that records Jean's static-first web
development preferences and helps coding agents choose technologies consistently.
It is a concise policy and router. It points to official, task-specific guidance
instead of copying technology tutorials into the skill.

## Development philosophy

- Inspect the project's requirements, dependencies, architecture, and deployment target.
- Prefer static generation and static export when they satisfy the site's requirements.
- Use build-time content and client-side interactivity without adding a runtime backend.
- Add runtime services only for features that require them. Keep hybrid runtimes focused.
- Preserve existing architecture during maintenance. Migrate only when requested.
- Support requested migrations with staged changes and checks for behavior and data.
- Load only official skills and documentation relevant to the task.
- Reuse existing components and design tokens. Keep the UI responsive and accessible.

## Preferred stack

| Area | Preferred technology |
| --- | --- |
| Web framework | Next.js |
| Default rendering | Static generation and static export when compatible |
| UI components | shadcn/ui |
| Styling | Tailwind CSS |
| Dynamic backend, when required | Convex when suitable |
| Relational backend, when required | PostgreSQL with Next.js, using Neon as the preferred serverless provider |
| Authentication, when required | Better Auth |
| Authentication components, when required | Better Auth UI from its shadcn registry |
| Transactional email, when required | Resend |
| Static hosting | A static asset host. Consider Cloudflare Pages or Workers Static Assets |
| Domains and DNS | Cloudflare |
| CAPTCHA and bot protection, when required | Cloudflare Turnstile |

## Architecture selection

Start new sites by checking whether every requested feature can be built and served
without a runtime server. If so, use static output. Next.js static export runs
build-time rendering and writes files for a static host. Review its unsupported runtime
features before selecting export. [The official integrations reference](references/official-integrations.md)
links the current Next.js and Cloudflare deployment guides.

If one feature needs server-side behavior, keep static routes static and add only the
runtime capability that feature needs. Choose Convex for a suitable dynamic backend.
Choose PostgreSQL with Neon when relational requirements justify it. Add authentication,
transactional email, or bot protection only when the product needs those features.

The skill also supports requested migrations between rendering modes, frameworks,
backends, authentication providers, and hosting platforms. It uses official guidance
for the source and target, then applies and verifies changes in stages while preserving
required behavior, data, URLs, and unrelated architecture.

Convex recommends Convex Auth for new Convex applications and notes fit gaps with
Better Auth. Better Auth also documents an integration with Convex. The skill keeps
Better Auth as Jean's preference when authentication is required and requires agents
to surface this tradeoff before choosing an implementation.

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
$jean-web-stack Create a static landing page with a client-side theme toggle. Avoid a
runtime backend unless a requirement needs one.
$jean-web-stack Add a private dashboard to this static site. Keep public routes static
and choose only the runtime services the feature requires.
$jean-web-stack Migrate this app to static export. Check runtime blockers, preserve URLs,
and implement the migration in verifiable stages.
$jean-web-stack Review this app's stack and recommend any changes without migrating
its existing architecture.
```

For technology-specific implementation, see the
[official skill and documentation map](references/official-integrations.md). It lists
verified sources, task-specific skill installation commands, compatibility notes, and
representative routing checks.

## Official skill integrations

The skill prioritizes guidance maintained by shadcn/ui, Convex, Neon, Better Auth,
Resend, Cloudflare, and the Better Auth UI project. A static site does not load
backend-specific skills. Use shadcn/ui guidance for component work and Cloudflare
guidance for Cloudflare deployment or DNS. Load backend-specific skills only when
requested functionality needs that technology. For migrations, load only official
guidance relevant to the source, target, and requested changes. Check which official
skills are already installed. Install a task-relevant skill only when authorized. If a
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

The preferred stack is credited to [Jean](https://github.com/jeantkg) from
[BedrockNexus](https://bedrocknexus.com/) on November 29, 2026.
