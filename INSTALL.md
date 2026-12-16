# Installing and publishing Be-Humanizer

This guide covers Claude Code, Claude on the web/Desktop, and compatible coding-agent platforms. Platform menus and support change; verify the linked vendor documentation if a step differs.

## 1. Claude Code

### Option A — Manual installation

From the directory where you want to clone the repository:

```bash
git clone https://github.com/VaibhavGovindwar/Be-Humanizer.git
mkdir -p ~/.claude/skills
cp -R Be-Humanizer/skills/be-humanizer ~/.claude/skills/be-humanizer
```

The repository is named `Be-Humanizer` (capitalization matters on case-sensitive filesystems); the skill folder is `skills/be-humanizer`.

For project-only installation, copy the skill into `.claude/skills/be-humanizer` inside that project instead.

Start a new Claude Code session and run:

```text
/skills
/be-humanizer
```

The first command lists discovered skills. The second explicitly invokes Be-Humanizer. A skill can also activate automatically when its description matches a writing task; automatic activation is not guaranteed for every prompt.

### Option B — Install as a Claude Code plugin

In a Claude Code session:

```text
/plugin marketplace add https://github.com/VaibhavGovindwar/Be-Humanizer
/plugin install be-humanizer@be-humanizer-marketplace
```

After installation, check `/plugin` and invoke the skill. The marketplace route is useful for updates:

```text
/plugin marketplace update be-humanizer-marketplace
```

### Validate before publishing

Run these commands from the repository root. Validate the plugin manifest and skill directory separately so the marketplace manifest does not hide component-level validation:

```bash
claude plugin validate . --strict
claude plugin validate skills --strict
python -m unittest discover -s tests -v
```

The repository root contains both marketplace and plugin manifests. Root validation checks the marketplace and plugin components; the second command explicitly checks the skills directory. Validation checks structure and metadata, not model behavior. Run the behavioral checks below as well.

### Test explicit invocation and automatic activation separately

**Explicit invocation**

1. Install the skill/plugin.
2. Start a fresh Claude Code session.
3. Type `/be-humanizer` and provide a draft containing several obvious generic patterns.
4. Confirm Claude reviews and rewrites the draft while preserving its facts and intended meaning.

**Automatic activation**

1. In a fresh session, do not mention Be-Humanizer or use a slash command.
2. Ask Claude to write a substantial article, report, or professional email.
3. Check whether the skill is selected and whether the output follows its rules.
4. Repeat with a short factual answer and with code-only work. The skill should not force unnecessary rewriting on tasks where prose refinement is irrelevant.

Record the Claude Code version, model, prompt, whether the skill activated, and the observed result. Do not describe automatic activation as guaranteed.

## 2. Claude on the web and Desktop

Claude's current Help Center describes uploading custom skills/plugins as a ZIP:

1. Ensure Code execution and file creation is enabled in Claude settings.
2. Open **Plugins** in the sidebar (or visit [claude.ai/plugins](https://claude.ai/plugins)).
3. Select **Add → Upload plugin**.
4. Upload the ZIP containing the `be-humanizer/` skill folder.
5. Enable the uploaded skill/plugin.

If the older **Customize → Skills** interface is shown, use **+ → Create skill → Upload a skill** instead. Custom uploads are private to your account unless you share or publish them through an eligible organization.

See [Claude's skill installation guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [custom skill packaging guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

## 3. Package the skill ZIP

From the repository root:

```bash
python scripts/package_skill.py
```

This creates `dist/be-humanizer.zip`. The archive must contain the folder itself at its root:

```text
be-humanizer.zip
└── be-humanizer/
    ├── SKILL.md
    └── references/
        └── wikipedia_patterns.md
```

Do not zip the entire repository for a personal skill upload. The package script intentionally includes only the skill folder and checks the archive layout.

## 4. Platform compatibility

See [COMPATIBILITY.md](COMPATIBILITY.md) for native skill loading, platform-specific paths, and custom-instruction workarounds. Slash-command syntax is platform-specific; `/be-humanizer` is not a universal command across all AI products.

## 5. Behavioral evaluation

Run the fixture integrity tests:

```bash
python -m unittest discover -s tests -v
```

Then use the scenarios in `tests/cases.json` with a compatible model. The cases include both AI-pattern clusters and ordinary human writing that should not be falsely labeled. Review meaning preservation, factual fidelity, tone, and unnecessary edits manually.

## Troubleshooting

- **Skill missing:** confirm the copied folder contains `SKILL.md` directly, not an extra nested folder; restart Claude Code and run `/skills`.
- **Slash command missing:** check that the skill name in YAML frontmatter is exactly `be-humanizer`, and that the plugin is enabled.
- **Marketplace plugin not found:** verify the marketplace and plugin names in `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json`.
- **Skill not activating automatically:** check its description and enablement. Automatic selection depends on task relevance; use `/be-humanizer` when you need explicit invocation.
- **Upload rejected:** inspect the ZIP layout and ensure `be-humanizer/SKILL.md` is at the expected path.
