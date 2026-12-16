# Installing and publishing Be-Humanizer

This covers three things: running it in Claude Code's terminal, running it on claude.ai (the web app), and getting it listed somewhere publicly discoverable.

Anthropic's docs for all of this live at code.claude.com/docs (Claude Code) and support.claude.com (claude.ai). The steps below match those docs as of this writing — Anthropic updates its UI and flows over time, so if a menu name doesn't match what you see, check those sites for the current wording.

---

## 1. Claude Code (terminal)

There are two ways to install a skill in Claude Code: copy it manually, or install it as a plugin through a marketplace. Either works; the plugin/marketplace route is the one that lets you (or anyone) later re-install with one command and get updates automatically.

### Option A — Manual copy (fastest for personal use)

```bash
git clone https://github.com/VaibhavGovindwar/Be-Humanizer.git
mkdir -p ~/.claude/skills
cp -r be-humanizer/skills/be-humanizer ~/.claude/skills/be-humanizer
```

- `~/.claude/skills/` installs it for every project on your machine (personal scope).
- To scope it to one project instead, copy into `.claude/skills/` inside that project's repo instead of your home directory.
- Start a new Claude Code session (or restart) — skills are picked up automatically, no further command needed.
- Confirm it loaded by running `/skills` inside a Claude Code session; `be-humanizer` should appear in the list.

To temporarily disable it without deleting it, rename the folder (e.g. `_be-humanizer`) so Claude Code no longer recognizes it; rename it back to re-enable.

### Option B — Plugin marketplace (one-command install + auto-updates)

This repo already ships a `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json`, so it works as its own marketplace. From inside a Claude Code terminal session:

```bash
/plugin marketplace add https://github.com/VaibhavGovindwar/Be-Humanizer
/plugin install be-humanizer@be-humanizer-marketplace
```

- The first command registers this GitHub repo as a marketplace Claude Code can pull from.
- The second installs the plugin (which bundles the `be-humanizer` skill) from that marketplace.
- Run `/plugin` at any time to browse everything you've added, or `/plugin marketplace update be-humanizer-marketplace` to pull the latest version after you push changes to the repo.

Before publishing changes, validate the manifest locally:

```bash
claude plugin validate ./be-humanizer
```

---

## 2. claude.ai (web and desktop app)

Skills on claude.ai require Code execution and file creation to be turned on first, then you upload the skill as a ZIP.

1. **Enable code execution** (if not already on):
   - Free / Pro / Max: **Settings → Capabilities** → turn on **Create and edit files** (this is the renamed "Code execution and file creation").
   - Team: enabled by default at the org level.
   - Enterprise: an Owner must go to **Organization settings → Plugins & skills → Policy** tab and enable both **Code execution and file creation** and **Skills**.
2. **Package the skill as a ZIP** (if you haven't already — this repo includes a ready-made one, `be-humanizer.skill`, which is just this same ZIP format under a different extension; rename it to `.zip` if the uploader asks for that extension specifically, or use the ZIP in `skills/be-humanizer/` directly):
   ```bash
   cd skills
   zip -r be-humanizer.zip be-humanizer
   ```
3. Go to **Customize → Skills**.
4. Click the **"+"** button, then **"+ Create skill."**
5. Select **"Upload a skill."**
6. Upload the ZIP (or the `.skill` file).
7. It now appears in your skills list — toggle it on.

Custom skills you upload are private to you until you explicitly share them. On Team/Enterprise plans, you can share a skill with specific people or groups via the "..." menu next to it, or publish it to your whole organization via **"Publish to org"** inside the skill's page (subject to admin review if your org requires it).

### Claude Cowork

If you use Cowork, install the same way via **Customize → "+" → Skills tab → Install**, or, since this repo is structured as a plugin, add the marketplace from Cowork's plugin settings by pointing it at this GitHub repo and installing from the list, same as the Claude Code plugin route above.

### Microsoft 365 add-ins (Excel, PowerPoint, Word, Outlook)

Any skill enabled in your claude.ai settings is also available in Claude's Microsoft 365 add-ins automatically — no separate install step. Type `/` in the add-in sidebar to see it listed alongside your other skills.

---

## 3. Getting it onto a publicly available plugin page

There are two distinct "public" surfaces, and they're not the same thing:

### A. Your own public marketplace (immediate, no review)

Because this repo already has `.claude-plugin/marketplace.json`, it **is** a public plugin marketplace the moment it's pushed to GitHub — anyone can run:

```
/plugin marketplace add https://github.com/VaibhavGovindwar/Be-Humanizer
/plugin install be-humanizer@be-humanizer-marketplace
```

No approval process, no waiting. This is the fastest path to "publicly installable." Share the two commands above (or the repo link) with anyone who wants it.

### B. Anthropic's community marketplace (listed centrally, requires review)

Anthropic also runs a curated public catalog — `claude-plugins-community` — that anyone can browse and install from without knowing your repo exists. Getting listed there goes through a submission form, not a pull request (PRs opened directly against Anthropic's marketplace repos are closed automatically):

1. Run `claude plugin validate ./be-humanizer` locally first and fix anything it flags.
2. Make sure `plugin.json` has real values for `description`, `author`, `homepage`, and `repository` (replace the placeholders in this repo's `.claude-plugin/plugin.json`), and add a `README.md` at the plugin root (already done here).
3. Submit through one of the in-app forms:
   - **claude.ai** — requires a Team or Enterprise organization with the Directory permission (Owners have this by default): `https://claude.ai/admin-settings/directory/submissions/plugins/new`
   - **Console** (for individual authors not on a Team/Enterprise org) — sign up at `https://platform.claude.com`, then submit at `https://platform.claude.com/plugins/submit`
4. Anthropic runs automated security screening on submission; there can be a delay before it shows up in the public catalog. Once listed, anyone can get it with:
   ```
   /plugin marketplace add anthropics/claude-plugins-community
   /plugin install be-humanizer@claude-community
   ```
5. Future pushes to your GitHub repo are picked up automatically after that — you don't need to resubmit the form for updates, only if you change something that requires re-review.

Note: Anthropic's fully official, Anthropic-maintained marketplace (`claude-plugins-official`) is curated at Anthropic's sole discretion and doesn't take outside submissions at all — the forms above only add a plugin to the *community* marketplace, which is still public and still centrally discoverable, just not Anthropic-authored.

---

## 4. Other AI platforms (ChatGPT, Gemini, and others)

`SKILL.md` isn't a Claude-only format anymore. In December 2025 Anthropic published **Agent Skills** as an open standard (a folder with a `SKILL.md` file, same shape as this one), and in October 2026 donated it to the **Agentic AI Foundation** under the Linux Foundation — the same neutral home as the Model Context Protocol. Anthropic reports more than 70 agent platforms now read `SKILL.md` natively, including OpenAI's Codex, Google's Gemini CLI, Cursor, GitHub Copilot, VS Code, and JetBrains' Junie. That means `skills/be-humanizer/` in this repo can be reused mostly as-is on several platforms — not just copy-pasted as plain instructions.

A quick note before the per-tool steps: this applies cleanly to **coding-agent tools** (CLIs and IDE agents). Consumer chat apps — the regular ChatGPT or Gemini web/mobile app, as opposed to Codex or Gemini CLI — don't have a folder-based skill loader, so for those you paste the content in as custom instructions instead (covered at the end of this section).

### The cross-tool shortcut: `.agents/skills/`

Several of these tools (Codex, Cursor, Gemini CLI, Copilot/VS Code, Windsurf, Antigravity) share a common convention and will pick up a skill from the same place, so you often don't need to copy it per tool:

```bash
mkdir -p .agents/skills       # project-level, current repo only
cp -r skills/be-humanizer .agents/skills/be-humanizer

# or, for every project on your machine:
mkdir -p ~/.agents/skills
cp -r skills/be-humanizer ~/.agents/skills/be-humanizer
```

If a specific tool below doesn't pick it up from `.agents/skills/`, use its own dedicated path instead.

### OpenAI Codex (CLI / IDE extension)

Codex uses the open Agent Skills format and discovers skills from the `.agents/skills/` locations above. If your Codex setup still relies on an `AGENTS.md` fallback instead of skills, point it at `skills/be-humanizer/SKILL.md` directly, or paste its contents into your `AGENTS.md`.

### Plain ChatGPT (web/mobile app, not Codex)

The consumer ChatGPT app doesn't load `SKILL.md` folders natively. The practical equivalent:
1. Open a **Custom GPT** (or a **Project** with custom instructions) in ChatGPT.
2. Paste the body of `skills/be-humanizer/SKILL.md` (everything below the YAML frontmatter) into the GPT's instructions field.
3. Upload `skills/be-humanizer/references/wikipedia_patterns.md` as a knowledge file so it can be retrieved when needed.
4. Since there's no automatic triggering, prompt it directly — e.g. "Apply the Be-Humanizer rules to this draft" — or add a line to the instructions telling it to apply the rules by default to any writing task.

### Google Gemini CLI

Gemini CLI supports `SKILL.md` natively:

```bash
# user-level, every project
mkdir -p ~/.gemini/skills
cp -r skills/be-humanizer ~/.gemini/skills/be-humanizer

# or project-level
mkdir -p .gemini/skills
cp -r skills/be-humanizer .gemini/skills/be-humanizer
```

Or install straight from the GitHub repo once it's pushed:
```bash
gemini skills install https://github.com/VaibhavGovindwar/Be-Humanizer.git --path skills/be-humanizer --consent
```
Run `/skills` inside Gemini CLI to confirm it loaded, and `/skills reload` if you added it while a session was already running. The first time it matches a task, Gemini CLI will show a confirmation prompt before activating it — that's expected.

### Plain Gemini (the consumer app, not Gemini CLI)

Same situation as plain ChatGPT: no native skill loader. Create a **Gem** in the Gemini app, paste the body of `SKILL.md` into its instructions, and attach `wikipedia_patterns.md` as a reference file if the Gem supports file attachments.

### Cursor

```bash
mkdir -p ~/.cursor/skills          # user-level
cp -r skills/be-humanizer ~/.cursor/skills/be-humanizer

# or project-level
mkdir -p .cursor/skills
cp -r skills/be-humanizer .cursor/skills/be-humanizer
```

### GitHub Copilot / VS Code

Copilot discovers skills from `.github/skills/`, `.claude/skills/`, or the shared `.agents/skills/` convention above, and lets you add more locations via the `chat.agentSkillsLocations` VS Code setting:

```bash
mkdir -p .github/skills
cp -r skills/be-humanizer .github/skills/be-humanizer
```

### JetBrains Junie

```bash
mkdir -p ~/.junie/skills           # user-level
cp -r skills/be-humanizer ~/.junie/skills/be-humanizer

# or project-level
mkdir -p .junie/skills
cp -r skills/be-humanizer .junie/skills/be-humanizer
```

### What I can't confirm

Adoption of this standard is moving fast and vendor UIs change — the exact menu steps for any consumer app's "custom instructions" feature, and the current list of which platforms support `SKILL.md` natively versus through a third-party bridge, are both worth checking directly against each vendor's current docs if something here doesn't match what you see.

---

## Troubleshooting

- **Skill doesn't trigger on `/be-humanizer`:** confirm it's enabled/toggled on, and that the skill name matches `be-humanizer` exactly in both the folder name and the `name:` field in `SKILL.md`'s frontmatter.
- **`claude plugin install` reports "not found in marketplace":** the plugin entry `name` in `marketplace.json` and the `name` in `plugin.json` must match exactly — this repo keeps both as `be-humanizer`.
- **Manual copy doesn't show up:** double-check you copied `skills/be-humanizer` (the folder containing `SKILL.md` directly), not the whole repo, into `~/.claude/skills/`.
