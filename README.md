# InkPad Notes Maker Skill (`inkpad`)

A lightweight, cross-platform AI skill & plugin for generating handwritten-style A4 study notes, formula sheets, chemistry reaction guides, and annotated code notebooks using the **InkPad** aesthetic.

## Features
- **Default Handwriting Font**: `Patrick Hand` (plus all 38 InkPad Google handwriting fonts).
- **Paper Styles**: `blank`, `ruled` (lines + rose margin), `grid`, `dots`, and `cornell`.
- **Low-Opacity Pastel Highlights**: Multi-color highlights (`0.25–0.45` opacity) so ink and math stay readable.
- **Boxes, Frames & Icons**: Callout boxes, `box` / `circle` / `cloud` enclosing frames, dotted dividers, and inline Lucide vector SVG icons.
- **STEM & Code**: Full **KaTeX** math (`$...$` / `$$...$$`), **mhchem** chemistry reactions (`\ce{...}`), bordered tables, and monospace code cards with handwritten annotations.
- **A4 PDF Export**: Print-ready HTML + `skills/inkpad/scripts/export_pdf.py` (headless Chrome/Edge).

---

## Repository Structure

```text
.
├── plugin.json                        # Antigravity plugin manifest
├── .claude-plugin/plugin.json         # Claude Code plugin manifest
└── skills/
    └── inkpad/
        ├── SKILL.md                   # Skill instructions (`inkpad`)
        ├── assets/template.html       # Base A4 HTML + KaTeX + mhchem shell
        └── scripts/export_pdf.py      # Headless Chrome/Edge PDF exporter
```

---

## Installation

### Quick Install (Universal `skills` CLI)
If you use [skills.sh](https://skills.sh/) (works across Antigravity, Claude Code, Codex, Cursor, and more):
```bash
npx skills add Anshyll07/notes-maker-skill
```

---

### 1. Antigravity
**Option A — Plugin (recommended):**
Clone into your Antigravity plugins directory:
- **Windows (PowerShell)**:
  ```powershell
  git clone https://github.com/Anshyll07/notes-maker-skill.git "$env:USERPROFILE\.gemini\config\plugins\inkpad"
  ```
- **macOS / Linux**:
  ```bash
  git clone https://github.com/Anshyll07/notes-maker-skill.git ~/.gemini/config/plugins/inkpad
  ```

**Option B — Standalone Skill only:**
Copy `skills/inkpad` to `~/.gemini/config/skills/inkpad` (global) or `.agents/skills/inkpad` (project).

---

### 2. Claude (Claude Code, Claude Desktop & claude.ai)
**Claude Code CLI (Plugin):**
```bash
git clone https://github.com/Anshyll07/notes-maker-skill.git
claude plugin add ./notes-maker-skill
```

**Claude Code CLI (Skill only):**
- **macOS / Linux**:
  ```bash
  git clone https://github.com/Anshyll07/notes-maker-skill.git /tmp/notes-maker-skill
  cp -r /tmp/notes-maker-skill/skills/inkpad ~/.claude/skills/inkpad
  ```
- **Windows (PowerShell)**:
  ```powershell
  git clone https://github.com/Anshyll07/notes-maker-skill.git "$env:TEMP\notes-maker-skill"
  Copy-Item -Recurse "$env:TEMP\notes-maker-skill\skills\inkpad" "$env:USERPROFILE\.claude\skills\inkpad"
  ```

**Claude Desktop / claude.ai:**
1. Zip the `skills/inkpad` folder (`inkpad.zip` containing `SKILL.md`, `assets/`, and `scripts/`).
2. Open **Settings → Capabilities → Skills → Upload skill** and select `inkpad.zip`.

---

### 3. OpenAI Codex CLI
Copy `skills/inkpad` into your Codex global skills folder (`~/.codex/skills/inkpad`) or a repo's `.agents/skills/inkpad`:

- **macOS / Linux**:
  ```bash
  git clone https://github.com/Anshyll07/notes-maker-skill.git /tmp/notes-maker-skill
  mkdir -p ~/.codex/skills
  cp -r /tmp/notes-maker-skill/skills/inkpad ~/.codex/skills/inkpad
  ```
- **Windows (PowerShell)**:
  ```powershell
  git clone https://github.com/Anshyll07/notes-maker-skill.git "$env:TEMP\notes-maker-skill"
  New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills" | Out-Null
  Copy-Item -Recurse "$env:TEMP\notes-maker-skill\skills\inkpad" "$env:USERPROFILE\.codex\skills\inkpad"
  ```

---

## Exporting Notes to PDF

Any generated `.html` note can be printed to PDF directly from a browser (`Ctrl+P` / `Cmd+P` → **Save as PDF**) or exported via Chrome/Edge headless:

```bash
python skills/inkpad/scripts/export_pdf.py my-notes.html my-notes.pdf
```
