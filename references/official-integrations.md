# Official skills and compatibility

The Agent Skills specification describes the skill directory and `SKILL.md` format.
It does not define how an agent installs or invokes skills. Check the active agent's
installed skills first. The commands below use the `skills` CLI. Add `--list` to
inspect available skill names without installing them. Install a selected official
skill into the current project only when authorized.

## Official skill sources

| Task | Official skill | Source | Install when needed |
| --- | --- | --- | --- |
| Add or customize shadcn/ui components | `shadcn` | [shadcn/ui skill](https://github.com/shadcn-ui/ui/tree/main/skills/shadcn) | `npx skills add shadcn-ui/ui --skill shadcn` |
| Start a Convex project | `convex-quickstart` | [Convex agent skills](https://github.com/convex/agent-skills) | `npx skills add convex/agent-skills --skill convex-quickstart` |
| Work with Neon Postgres | `neon-postgres` | [Neon agent skills](https://github.com/neondatabase/agent-skills/tree/main/skills/neon-postgres) | `npx skills add neondatabase/agent-skills --skill neon-postgres` |
| Configure Better Auth | `better-auth-best-practices` | [Better Auth skills](https://github.com/better-auth/skills) | `npx skills add better-auth/skills --full-depth --skill better-auth-best-practices` |
| Configure email verification and password reset | `email-and-password-best-practices` | [Better Auth skills](https://github.com/better-auth/skills) | `npx skills add better-auth/skills --full-depth --skill email-and-password-best-practices` |
| Build Better Auth React or shadcn UI | `better-auth-ui-react` | [Better Auth UI skills](https://github.com/better-auth-ui/better-auth-ui/tree/main/packages/react/skills/better-auth-ui-react) | `npx skills add better-auth-ui/better-auth-ui --full-depth --skill better-auth-ui-react` |
| Send email with Resend | `resend` | [Resend agent skills](https://github.com/resend/resend-skills/tree/main/skills/resend) | `npx skills add resend/resend-skills --skill resend` |
| Choose Cloudflare products, hosting, or DNS | `cloudflare` | [Cloudflare skills](https://github.com/cloudflare/skills/tree/main/skills/cloudflare) | `npx skills add cloudflare/skills --skill cloudflare` |
| Deploy a Next.js app to Cloudflare Workers | `nextjs-on-cloudflare` | [Cloudflare skills](https://github.com/cloudflare/skills) | `npx skills add cloudflare/skills --skill nextjs-on-cloudflare` |
| Migrate Next.js to vinext | `migrate-to-vinext` | [Cloudflare vinext skill](https://github.com/cloudflare/vinext) | `npx skills add cloudflare/vinext --skill migrate-to-vinext` |
| Integrate Cloudflare Turnstile | `turnstile-spin` | [Cloudflare Turnstile skill](https://github.com/cloudflare/skills/tree/main/skills/turnstile-spin) | `npx skills add cloudflare/skills --skill turnstile-spin` |

For Convex code changes, the `convex` entry skill routes to a current specialist such
as `convex-expert` or `convex-add`. For Neon product selection, use `neon`. For React
email templates, load `react-email` only when template work is part of the task. For
static sites, do not load backend, database, authentication, email, or Turnstile skills.
Load the `shadcn` skill only for component work and Cloudflare guidance only for a
Cloudflare-specific deployment, DNS, or protection task. Load
`nextjs-on-cloudflare` only when a required Next.js runtime is deployed to Workers.
Load `migrate-to-vinext` only when a Next.js migration to vinext is requested. Do not
load every skill in a source repository.

The Better Auth UI installation command is separate from Agent Skill installation. In
an existing shadcn/ui project, add its authentication components with
`npx shadcn@latest add @better-auth-ui/auth`. Its current quick start lists Better Auth,
shadcn/ui, and Sonner as prerequisites.

## Compatibility references

| Combination | Official documentation | Guidance |
| --- | --- | --- |
| Next.js static generation and export | [Next.js static exports](https://nextjs.org/docs/app/guides/static-exports) | Build-time Server Components, Client Components, and static output are supported. Static export does not provide a Next.js runtime. Request-dependent Route Handlers, Server Actions, cookies, ISR, rewrites, and the default image optimizer are examples of unsupported features. Check the current list against the requirements. |
| Static Next.js on Cloudflare Pages | [Cloudflare Pages static Next.js guide](https://developers.cloudflare.com/pages/framework-guides/nextjs/deploy-a-static-nextjs-site/), [Pages build configuration](https://developers.cloudflare.com/pages/configuration/build-configuration/) | Cloudflare documents static export with `npx next build` and the `out` build directory. Choose Pages when its static deployment model and routing fit the site. |
| Static assets on Cloudflare Workers | [Workers Static Assets](https://developers.cloudflare.com/workers/static-assets/) | Workers can serve uploaded assets directly without invoking Worker code for matching files. Add Worker code only when a runtime feature needs it. |
| Next.js runtime on Cloudflare Workers | [Cloudflare Next.js guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/), [vinext compatibility check](https://developers.cloudflare.com/workers/static-assets/migration-guides/vercel-to-workers/nextjs/) | Cloudflare currently recommends vinext for new Next.js Workers deployments and labels it beta. Run its compatibility check and verify the feature matrix before adopting it. Static Next.js deployments should use the Pages guide when its constraints fit. |
| Next.js and Convex | [Convex Next.js quickstart](https://docs.convex.dev/quickstart/nextjs) | Convex documents a Next.js App Router setup. Check current hosting and authentication requirements separately. |
| Next.js and Neon PostgreSQL | [Neon Next.js guide](https://neon.com/docs/guides/nextjs) | Neon documents connecting Next.js to Postgres. Follow the guide that matches the app's router, installed driver, and current Next.js features. |
| Better Auth and Next.js | [Better Auth Next.js integration](https://better-auth.com/docs/integrations/next) | Better Auth documents route-handler and client setup for Next.js. Use version-matched docs. |
| Better Auth and PostgreSQL on Neon | [Better Auth relational database adapters](https://better-auth.com/docs/adapters/other-relational-databases) | Better Auth lists PostgreSQL and Neon dialect support. Confirm the chosen adapter and driver against the current project. Neon's managed auth is a separate product choice. |
| Better Auth and Convex | [Better Auth Convex integration](https://better-auth.com/docs/integrations/convex), [Convex Auth guidance](https://docs.convex.dev/auth/convex-auth/) | Better Auth documents an integration using `@convex-dev/better-auth`, which Convex maintains. Convex recommends Convex Auth for new Convex projects and says Better Auth has integration points that do not fit as well. Preserve Jean's Better Auth preference, state this tradeoff, and verify required features before implementation. |
| Better Auth UI and shadcn/ui | [Better Auth UI shadcn quick start](https://better-auth-ui.com/docs/shadcn), [Next.js integration guide](https://better-auth-ui.com/docs/shadcn/integrations/nextjs) | The UI is distributed through a shadcn registry. Follow the current Next.js guide and reuse the project's configured component base. |
| Resend and Next.js | [Resend Next.js guide](https://resend.com/nextjs), [Better Auth email callbacks](https://better-auth.com/docs/concepts/email), [Resend sending skill](https://github.com/resend/resend-skills/tree/main/skills/resend) | Use Resend from server-side code for transactional messages. Connect Better Auth verification and reset callbacks to the provider using the current API docs. |
| Cloudflare Turnstile | [Turnstile setup](https://developers.cloudflare.com/turnstile/get-started/), [server-side validation](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/) | A browser widget alone is incomplete. Validate each token on the server with Siteverify. Keep the secret off the client. |
| Cloudflare DNS | [Cloudflare DNS docs](https://developers.cloudflare.com/dns/) | Use current DNS documentation for zone, record, and proxy decisions. DNS hosting does not require moving the application runtime to Cloudflare. |

These sources document integration paths, not universal compatibility across every
version, runtime, or hosting provider. Inspect the project's installed versions and
deployment environment before implementing a combination.

## Representative routing checks

These scenarios check that the skill makes consistent choices and keeps context
focused. The expected routes ensure that static work does not acquire backend
dependencies, runtime infrastructure, or unrelated skills.

| Scenario | Expected route |
| --- | --- |
| Create a new Next.js app with Convex | Use Convex because the requested application needs that backend. Load `convex-quickstart` for setup. |
| Create a Next.js app with relational data | Use PostgreSQL with Neon when relational needs justify it. Load `neon-postgres` for database work. |
| Implement authentication | Prefer Better Auth and load `better-auth-best-practices`. Surface the Convex Auth tradeoff when Convex is selected. |
| Add authentication pages | Use Better Auth UI's official shadcn registry and load `better-auth-ui-react` if installed. |
| Send verification and reset email | Use Resend in the relevant Better Auth callbacks. Load `resend` for sending and `react-email` only for template work. |
| Protect a form with Turnstile | Use Cloudflare's Turnstile guidance and server-side Siteverify. Load `turnstile-spin` for end-to-end integration if available. |
| Add a shadcn component | Reuse installed components or the official registry. Load only the `shadcn` skill for the component task. |
| Maintain an existing app | Inspect the architecture and preserve it. Do not migrate the backend unless requested. |
| Work across several technologies | Keep static routes static and load only the official skills needed for requested runtime features. |
| An official skill is missing | Use that provider's official documentation. Do not invent a skill or assume the runtime can install one. |
| Create a static landing page | Use Next.js static output, shadcn/ui, and Tailwind CSS. Add no runtime backend or backend-specific skill. |
| Create a portfolio website | Generate pages and content at build time. Add no database, auth, runtime service, or backend skill without a requirement. |
| Create a documentation website with build-time content generation | Generate documentation at build time and serve static files. Do not add a server or backend skill. |
| Create a static Next.js website with client-side interactivity | Use Client Components and browser APIs for client-side interactivity. Add no API, database, or runtime backend unless required. |
| Deploy a static website through Cloudflare | Use Cloudflare Pages for a compatible Next.js static export or Workers Static Assets when deployment needs fit. Load Cloudflare guidance for this deployment and add no Worker runtime unless required. |
| Add a dynamic feature to an otherwise static website | Keep static pages and use a hybrid architecture. Add only the runtime capability and official skill needed by that feature. |
| Maintain an existing static website | Preserve its existing framework, build, and deployment architecture. Add no backend or runtime infrastructure without a requirement. |
| Migrate an existing project on request | Inspect source and target constraints, use official migration guidance for both, migrate in verified stages, preserve required behavior and data, and report rollback or cutover steps. |
