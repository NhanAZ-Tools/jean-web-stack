---
name: jean-web-stack
description: "Choose Jean's static-first web stack, support requested web architecture migrations, add runtime services only when functionality requires them, and route tasks to relevant official skills. Use when creating, deploying, maintaining, or migrating a web project."
---

# Jean's Web Development Stack

Use this skill as a concise technology policy and router. Keep implementation details
in project conventions and current official documentation.

## Preferred choices

- Use Next.js for the framework, shadcn/ui for components, and Tailwind CSS for styling.
- Prefer static generation and static export when the requirements and deployment
  target support them. Build content and fetch data at build time when appropriate.
- Use Convex when required dynamic functionality needs a backend and Convex fits.
- Choose Next.js with PostgreSQL when relational requirements justify it. Prefer Neon
  for serverless PostgreSQL.
- Use Better Auth, its shadcn registry, Resend, and Cloudflare Turnstile only when the
  project requires authentication, auth UI, transactional email, or bot protection.
- Use Cloudflare for domain management and DNS. Consider its static hosting when it
  fits the deployment requirements.

## Select and preserve the architecture

1. Inspect project manifests, lockfiles, framework, rendering mode, data needs, and
   deployment constraints before choosing or adding technology.
2. For a new site, first decide whether its requirements need a runtime backend. If
   they do not, prefer static generation or export. Client-side interactivity and
   build-time content do not by themselves require a backend.
3. Do not add server-side rendering, API routes, server actions, databases,
   authentication, backend services, or runtime infrastructure without a feature that
   requires them. When only one feature needs a runtime, keep the rest static and use a
   hybrid architecture.
4. Preserve an established project's architecture. Migrate only when requested.
5. When a runtime backend is required, prefer Convex when it fits. Use Next.js with
   PostgreSQL and Neon when relational needs justify that architecture. Add auth,
   email, and bot protection only for corresponding product requirements.
6. Check current official documentation for static export support, platform
   compatibility, and deployment limits. Do not hardcode dependency versions here.

For Next.js on Cloudflare, use Pages for static exports when its deployment model fits.
Use Workers Static Assets or a Workers Next.js adapter only when the deployment needs
them. Check the current official guide and adapter compatibility before selecting a
runtime.

When authentication is required with Convex, Convex recommends Convex Auth for new
projects and notes integration gaps with Better Auth. Keep Better Auth as Jean's
preference, explain the tradeoff, and verify feature needs before implementation.

## Migrate on request

- Follow the requested deliverable. Plan when asked to plan and implement when asked to
  migrate. Do not stop at a plan when implementation was requested.
- Inspect the source architecture, required behavior, data, routes, authentication, and
  deployment constraints. Define the target and scope from the request.
- Use current official migration guidance or relevant skills for the source and target.
  If no migration skill exists, use their official documentation. Load no unrelated
  skills.
- Migrate in small, verifiable stages. Preserve required behavior, data, URLs, and
  unrelated architecture. Validate each changed boundary and report compatibility
  gaps, rollback options, and any cutover that remains.

## Route to relevant official guidance

Read [the official skills and documentation map](references/official-integrations.md)
only for technologies involved in the task. For a purely static site, do not load
backend, database, authentication, email, or Turnstile skills. Load shadcn/ui guidance
when changing components and Cloudflare guidance when configuring its hosting, DNS, or
protection. Load backend-specific skills only when the requested feature needs that
technology. For migrations, use official guidance for both ends and a migration-specific
skill when one exists. Check installed skills first, use official docs when a skill or
runtime capability is unavailable, and do not install skills without authorization.

## UI conventions

- Reuse project components, design tokens, and shadcn/ui patterns. Prefer official
  registries to duplicating available components.
- Keep layouts responsive and accessible. Match the project's visual language instead
  of introducing another component library.
- Avoid dedicated UI/UX and frontend design skills by default. Load accessibility
  guidance when requested or when the task requires an audit.
- Keep implementation focused. Verify the changed boundary and report architecture
  choices and relevant compatibility limits.
