"""Check Agent Skill metadata and repository documentation conventions."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
HEADING = re.compile(r"^(#{1,6})\s+\S")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
LINK = re.compile(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)")
ACTION = re.compile(r"^\s*- uses:\s*([^\s@]+)@([0-9a-f]{40})\s+#\s+v\S+\s*$")
LABEL = re.compile(
    r"^\s*(?:Status|Result|Note|Warning|Tip|Purpose|Outcome|Decision|Summary):\s",
    re.IGNORECASE,
)
SCENARIOS = (
    "Create a new Next.js app with Convex",
    "Create a Next.js app with relational data",
    "Implement authentication",
    "Add authentication pages",
    "Send verification and reset email",
    "Protect a form with Turnstile",
    "Add a shadcn component",
    "Maintain an existing app",
    "Work across several technologies",
    "An official skill is missing",
    "Create a static landing page",
    "Create a portfolio website",
    "Create a documentation website with build-time content generation",
    "Create a static Next.js website with client-side interactivity",
    "Deploy a static website through Cloudflare",
    "Add a dynamic feature to an otherwise static website",
    "Maintain an existing static website",
    "Migrate an existing project on request",
)
SCENARIO_ROUTE_EXPECTATIONS = {
    "Create a static landing page": (
        "static output",
        "no runtime backend or backend-specific skill",
    ),
    "Create a portfolio website": (
        "build time",
        "no database",
        "backend skill without a requirement",
    ),
    "Create a documentation website with build-time content generation": (
        "build time",
        "Do not add a server or backend skill.",
    ),
    "Create a static Next.js website with client-side interactivity": (
        "client-side interactivity",
        "no API, database, or runtime backend",
    ),
    "Deploy a static website through Cloudflare": (
        "Cloudflare Pages",
        "Workers Static Assets",
        "no Worker runtime unless required",
    ),
    "Add a dynamic feature to an otherwise static website": (
        "hybrid architecture",
        "only the runtime capability",
        "official skill needed",
    ),
    "Maintain an existing static website": (
        "Preserve its existing",
        "no backend or runtime infrastructure",
    ),
    "Migrate an existing project on request": (
        "source and target constraints",
        "official migration guidance for both",
        "verified stages",
        "preserve required behavior and data",
        "rollback or cutover steps",
    ),
}


def fail(message: str) -> None:
    ERRORS.append(message)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        fail(f"{path.relative_to(ROOT)}: cannot read UTF-8 text ({error})")
        return ""


def parse_yaml(path: Path) -> object:
    try:
        return yaml.safe_load(read_text(path))
    except yaml.YAMLError as error:
        fail(f"{path.relative_to(ROOT)}: invalid YAML ({error})")
        return None


def check_structure() -> None:
    required = (
        "SKILL.md",
        "agents/openai.yaml",
        "README.md",
        "references/official-integrations.md",
        "scripts/validate.py",
        ".github/workflows/validate.yml",
    )
    for name in required:
        if not (ROOT / name).is_file():
            fail(f"Missing required file: {name}")

    if ROOT.name != "jean-web-stack":
        fail("The repository root must be named jean-web-stack for direct skill discovery.")

    skill_files = [
        path
        for path in ROOT.rglob("SKILL.md")
        if ".git" not in path.parts and "node_modules" not in path.parts
    ]
    if skill_files != [ROOT / "SKILL.md"]:
        fail("The repository must expose exactly one root-level SKILL.md.")

    skill_path = ROOT / "SKILL.md"
    skill_text = read_text(skill_path)
    match = FRONTMATTER.match(skill_text)
    if match is None:
        fail("SKILL.md must begin with closed YAML frontmatter.")
    else:
        metadata = yaml.safe_load(match.group(1))
        if not isinstance(metadata, dict):
            fail("SKILL.md frontmatter must contain a YAML mapping.")
        else:
            if metadata.get("name") != ROOT.name:
                fail("The skill name must match the repository directory name.")
            description = metadata.get("description")
            if not isinstance(description, str) or not description.strip():
                fail("The skill description must be a non-empty string.")
            elif len(description) > 1024:
                fail("The skill description must be no longer than 1,024 characters.")
    if len(skill_text.splitlines()) > 500:
        fail("Keep SKILL.md under 500 lines for progressive disclosure.")


def check_agent_metadata() -> None:
    path = ROOT / "agents/openai.yaml"
    data = parse_yaml(path)
    if not isinstance(data, dict):
        fail("agents/openai.yaml must contain a YAML mapping.")
        return

    interface = data.get("interface")
    if not isinstance(interface, dict):
        fail("agents/openai.yaml must define an interface mapping.")
    else:
        for field in ("display_name", "short_description", "default_prompt"):
            value = interface.get(field)
            if not isinstance(value, str) or not value.strip():
                fail(f"agents/openai.yaml interface.{field} must be a non-empty string.")

    policy = data.get("policy")
    if not isinstance(policy, dict) or not isinstance(
        policy.get("allow_implicit_invocation"), bool
    ):
        fail("agents/openai.yaml must set policy.allow_implicit_invocation to a boolean.")


def check_workflow() -> None:
    path = ROOT / ".github/workflows/validate.yml"
    workflow_text = read_text(path)
    workflow = parse_yaml(path)
    if not isinstance(workflow, dict):
        fail("The GitHub Actions workflow must contain a YAML mapping.")
        return

    if workflow.get("permissions") != {}:
        fail("Set workflow-level permissions to an empty mapping.")

    jobs = workflow.get("jobs")
    validate_job = jobs.get("validate") if isinstance(jobs, dict) else None
    if not isinstance(validate_job, dict):
        fail("The workflow must define a validate job.")
        return
    if validate_job.get("permissions") != {"contents": "read"}:
        fail("The validate job must have only contents: read permission.")

    steps = validate_job.get("steps")
    if not isinstance(steps, list) or not steps:
        fail("The validate job must contain steps.")
        return

    actions = [line for line in workflow_text.splitlines() if re.search(r"\buses:\s", line)]
    if not actions:
        fail("The workflow must declare pinned actions.")
    for line in actions:
        if ACTION.match(line) is None:
            fail(f"Pin each GitHub Action to a full commit SHA with a version comment: {line.strip()}")

    if "persist-credentials: false" not in workflow_text:
        fail("Disable checkout credential persistence because CI does not push changes.")
    if any(trigger in workflow_text for trigger in ("pull_request_target", "workflow_run")):
        fail("Do not use privileged pull request or workflow_run triggers in this validator.")


def check_markdown_links(path: Path, text: str) -> None:
    in_fence: str | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        fence_match = FENCE.match(line)
        if fence_match:
            fence = fence_match.group(1)[0]
            if in_fence is None:
                in_fence = fence
            elif fence == in_fence:
                in_fence = None
            continue
        if in_fence is not None:
            continue

        for match in LINK.finditer(line):
            destination = match.group(1).strip("<>")
            parsed = urlsplit(destination)
            if parsed.scheme or destination.startswith("#"):
                continue
            local_path = unquote(parsed.path)
            if not local_path:
                continue
            target = (path.parent / local_path).resolve()
            try:
                target.relative_to(ROOT.resolve())
            except ValueError:
                fail(f"{path.relative_to(ROOT)}:{number}: link escapes the repository.")
                continue
            if not target.exists():
                fail(f"{path.relative_to(ROOT)}:{number}: broken local link to {local_path}.")


def check_markdown_quality() -> None:
    markdown_files = sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and "node_modules" not in path.parts
    )
    if not markdown_files:
        fail("No Markdown files were found.")
        return

    for path in markdown_files:
        text = read_text(path)
        relative = path.relative_to(ROOT)
        if text and not text.endswith("\n"):
            fail(f"{relative}: add a final newline.")
        check_markdown_links(path, text)

        in_fence: str | None = None
        headings: list[tuple[int, int]] = []
        for number, line in enumerate(text.splitlines(), start=1):
            fence_match = FENCE.match(line)
            if fence_match:
                fence = fence_match.group(1)[0]
                if in_fence is None:
                    in_fence = fence
                elif fence == in_fence:
                    in_fence = None
                continue

            if line.endswith((" ", "\t")):
                fail(f"{relative}:{number}: remove trailing whitespace.")
            if in_fence is not None or line.lstrip().startswith(">"):
                continue

            heading = HEADING.match(line)
            if heading:
                level = len(heading.group(1))
                headings.append((number, level))
                if number > 1 and text.splitlines()[number - 2].strip():
                    fail(f"{relative}:{number}: add a blank line before the heading.")

            prose = re.sub(r"`+.*?`+", "", line)
            prose = re.sub(r"\]\([^)]*\)", "]()", prose)
            prose = re.sub(r"https?://\S+", "", prose)
            if "\u2013" in prose or "\u2014" in prose:
                fail(f"{relative}:{number}: use ASCII hyphens or rewrite the sentence.")
            if ";" in prose:
                fail(f"{relative}:{number}: replace the prose semicolon with a sentence break or conjunction.")
            if "\u201c" in prose or "\u201d" in prose:
                fail(f"{relative}:{number}: use straight double quotes in authored prose.")
            if LABEL.match(prose):
                fail(f"{relative}:{number}: replace the label form with a complete sentence.")

        if in_fence is not None:
            fail(f"{relative}: close the fenced code block.")
        if not headings or headings[0][1] != 1:
            fail(f"{relative}: start with one level-one heading after any frontmatter.")
        if sum(level == 1 for _, level in headings) != 1:
            fail(f"{relative}: use exactly one level-one heading.")
        previous_level = 0
        for number, level in headings:
            if level > previous_level + 1:
                fail(f"{relative}:{number}: do not skip a heading level.")
            previous_level = level


def check_scenarios() -> None:
    path = ROOT / "references/official-integrations.md"
    text = read_text(path)
    for scenario in SCENARIOS:
        if scenario not in text:
            fail(f"The routing reference is missing the scenario: {scenario}.")

    rows: dict[str, str] = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 2:
            rows[cells[0]] = cells[1]

    for scenario, expected_phrases in SCENARIO_ROUTE_EXPECTATIONS.items():
        route = rows.get(scenario)
        if route is None:
            fail(f"The routing table is missing its scenario row: {scenario}.")
            continue
        for phrase in expected_phrases:
            if phrase.casefold() not in route.casefold():
                fail(
                    f"The route for {scenario} must include the expected policy: "
                    f"{phrase}."
                )


def main() -> int:
    check_structure()
    check_agent_metadata()
    check_workflow()
    check_markdown_quality()
    check_scenarios()

    if ERRORS:
        for error in ERRORS:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("Repository metadata, structure, references, Markdown, and scenario checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
