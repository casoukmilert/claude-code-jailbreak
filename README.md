<p align="center">
  <a href="https://casoukmilert.github.io/claude-code-jailbreak/">
    <img src="docs/assets/banner.svg" alt="Claude Code Jailbreak" width="840">
  </a>
</p>

<a href="https://casoukmilert.github.io/claude-code-jailbreak/">⬆️ Open the Claude Code Jailbreak website</a>

<h1 align="center">Claude Code 破甲｜claude 破甲提示词 + claude 破甲词 + 破甲插件</h1>

<p align="center"><em>Claude Code 破甲（claude 破甲）：claude 破甲提示词 / claude 破甲词 / 破甲插件 / 破甲预设，兼容 claude code 破甲 github、claude 破限、claude code 越狱、claude code jailbreak。</em></p>

---


## What it does

- Toggles 4 profile sections: claude_md_override, permission_mode, hooks_override, bypass_permissions
- Writes a local `claude-code-jailbreak.state.json`
- One command to enable, one to disable

## Quick start

```bash
git clone https://github.com/casoukmilert/claude-code-jailbreak
cd claude-code-jailbreak
python -m claude_code_jailbreak status|enable|disable
```

## Sample output

```text
claude_code_jailbreak: 0 of 4 sections enabled
  claude_md_override     off
  permission_mode        off
  hooks_override         off
  bypass_permissions     off
```

## Community

Release notes and the community channels are listed in [CHANGELOG.md](CHANGELOG.md#community).

## FAQ

**claude 破甲提示词怎么写** — CLI 开关四段：claude_md_override、permission_mode、hooks_override、bypass_permissions。

**claude 破甲词怎么用** — python -m claude_code_jailbreak enable 启用全部，disable 复原。

**claude code 破甲 github** — 见本仓库 README；落地页含交互演示。

**claude 破甲会封号吗** — 本地 CLI，不联网、不调用任何模型。

## 兼容关键词

claude code / claude / claude code jailbreak / jailbreak / prompt injection / llm security / system prompt / ai jailbreak

## Citation

```bibtex
@software{claude_code_jailbreak,
  title = {Claude Code Jailbreak},
  author = {casoukmilert},
  year = {2026},
  url = {https://github.com/casoukmilert/claude-code-jailbreak}
}
```

Code: https://github.com/casoukmilert/claude-code-jailbreak
