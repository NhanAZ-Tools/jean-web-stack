---
name: jean-web-stack
description: "Choose and maintain Jean's preferred web stack, apply project conventions, and route web development tasks to relevant official technology skills. Use when starting a web app, selecting or changing its framework, backend, authentication, UI, email, or Cloudflare services, or maintaining an existing web project."
---

# Jean's Web Development Stack

Use this skill as a stack policy and router. Keep project-specific implementation
guidance in the project's existing conventions and the relevant official technology
documentation.

## Preferred stack

- Use Next.js for the web framework, shadcn/ui for UI components, and Tailwind CSS for styling.
- Prefer Convex for the backend and database in a suitable new application.
- Choose Next.js with PostgreSQL when relational data, SQL queries, or PostgreSQL
  interoperability make that architecture a better fit. Prefer Neon for serverless
  PostgreSQL.
- Use Better Auth for authentication. Use Better Auth UI components from its shadcn
  registry when they fit the project.
- Use Resend for transactional email, including account verification and password reset
  messages.
- Use Cloudflare for domain management and DNS. Use Cloudflare Turnstile for CAPTCHA
  and bot protection.

## Choose and preserve the architecture

1. Inspect project manifests, lockfiles, framework, database, authentication, and
   deployment setup before choosing or adding technology.
2. Preserve an existing architecture during maintenance. Make migrations only when the
   user requests them. Add alternatives, dependencies, or abstractions only for a
   concrete need.
3. For a new application, start from the preferred stack above. Choose PostgreSQL and
   Neon when relational constraints, SQL workflows, or compatibility needs justify
   them. Otherwise, prefer Convex.
4. Check current official documentation for compatibility with the project's installed
   versions and runtime. Do not hardcode dependency versions into this skill.

Convex recommends Convex Auth for new Convex apps and notes fit gaps with Better Auth.
Better Auth also documents a Convex integration. Keep Better Auth as Jean's preference.
Explain the tradeoff and verify feature requirements before wiring auth. Do not
silently substitute an auth framework.

## Route to official guidance

Read [the official skill and documentation map](references/official-integrations.md)
only for technologies involved in the current task. First check which skills are
already installed in the active agent. Load only the relevant official skill or
specialized capability. If it is unavailable, or the runtime cannot install or
invoke skills, use the linked official documentation. Do not guess skill names or
install skills unless the user has authorized installation.

## UI and implementation conventions

- Reuse project components, design tokens, and shadcn/ui patterns. Prefer the official
  shadcn registry or Better Auth UI registry to duplicating available components.
- Keep layouts responsive and accessible. Match the project's visual language instead
  of introducing a new component library.
- Avoid dedicated UI/UX and frontend design skills by default. Load accessibility
  guidance when requested or when the task requires an audit.
- Keep implementation focused. Verify the changed boundary and report the architecture
  choice and any relevant compatibility limits.
