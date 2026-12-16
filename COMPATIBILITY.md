# Be-Humanizer platform compatibility

This matrix distinguishes native skill loading from manual instruction reuse. Support can change by product version and account settings; verify vendor documentation before promising compatibility.

| Platform / surface | Skill loading | Invocation | Notes |
|---|---|---|---|
| Claude Code | Native Agent Skill and Claude plugin | `/be-humanizer` (skill name) | Manual folder install or plugin marketplace. |
| Claude web / Desktop | Upload custom skill/plugin ZIP | Select the enabled skill or type `/` where supported | Current Help Center documents Plugins → Add → Upload plugin; older UI may show Customize → Skills. |
| Claude Cowork | Plugin/skill support | Slash command or natural-language task | Depends on current Cowork interface and installed plugin. |
| OpenAI Codex CLI / IDE | Agent Skills support, subject to client/version | Agent skill discovery; not assume Claude slash command | Install in the documented Codex skill directory. |
| ChatGPT web / mobile | No direct generic `SKILL.md` folder loader | Use a Custom GPT or Project instructions where available | Paste the skill instructions and attach the reference file; not equivalent to native skill installation. |
| Gemini CLI | Agent Skill support depends on current CLI version | Gemini CLI skill invocation | Follow current Gemini CLI documentation and skill path conventions. |
| Gemini consumer app | No generic folder-based loader | Gem instructions | Copy the core instructions into a Gem; attach reference material if supported. |
| Cursor | Agent Skill support depends on version/configuration | Cursor's skill discovery/invocation | Use its documented skill path; do not assume Claude's command syntax. |
| GitHub Copilot / VS Code | Agent Skill support depends on product/version/settings | Copilot's skill discovery | Use a supported skill location and verify in the current client. |
| Other Agent Skills-compatible agents | Conditional | Agent-specific | Shared `SKILL.md` format does not guarantee identical discovery, activation, or slash commands. |

## Support labels

- **Native:** the platform has a documented skill loader for the skill format.
- **Instruction reuse:** copy the rules into a platform-specific instruction field; this is not native skill installation.
- **Conditional:** support varies by version, extension, configuration, or product surface and must be tested.

## Guarantees we do not make

- A single slash command works on every platform.
- Every platform automatically activates the skill for every writing task.
- Pattern-based review can reliably determine whether a human or AI wrote a passage.
- Rewriting can guarantee a particular AI-detector score or evade every detector.
