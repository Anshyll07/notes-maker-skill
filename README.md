# InkPad Notes Maker Skill (`inkpad`)

A lightweight, cross-platform AI skill & plugin for generating handwritten-style study notes, formula sheets, chemistry reaction guides, and annotated code notebooks using the **InkPad** aesthetic.

## Features
- **Handwriting Fonts**: `Patrick Hand` default (plus 38 English fonts, **Hindi** via `Kalam` / `Hindi Type` / `Kruti Dev`, and **Chinese** via `Liu Jian Mao Cao`).
- **Paper Styles & Page Presets**: `blank`, `ruled` (lines + rose margin), `grid`, `dots`, and `cornell` across **A4 Portrait**, **A4 Landscape**, **US Letter**, **16:9 Slides**, and **Square** sizes.
- **Light & Dark Notebook Mode**: Standard paper or chalkboard `.theme-dark` mode.
- **Low-Opacity Pastel Highlights**: Multi-color highlights (`0.25–0.45` opacity) so ink and math stay readable.
- **Boxes, Frames & Icons**: Callout boxes, `box` / `circle` / `cloud` enclosing frames, dotted dividers, and inline Lucide vector SVG icons.
- **STEM, Diagrams & Code**: **KaTeX** math (`$...$` / `$$...$$`), **mhchem** chemistry reactions (`\ce{...}`), **SmilesDrawer** skeletal organic structures (`data-smiles`), **Rough.js** sketchy shapes/plots, **Mermaid** hand-drawn flowcharts, bordered tables, and monospace code cards with handwritten notes.
- **Validation & PDF Export**: `check_notes.py` (catches raw/unbalanced math) and `export_pdf.py` (headless Chrome/Edge PDF export).

---

## Repository Structure

```text
.
├── plugin.json                        # Antigravity plugin manifest
├── .claude-plugin/plugin.json         # Claude Desktop / Code plugin manifest
└── skills/
    └── inkpad/
        ├── SKILL.md                   # Skill instructions (`inkpad`)
        ├── assets/
        │   ├── template.html          # Base HTML + KaTeX + mhchem + SmilesDrawer + Rough.js + Mermaid
        │   └── fonts/                 # Hindi_Type.ttf & Kruti_Dev.ttf
        └── scripts/
            ├── check_notes.py         # Math & page sanity checker
            └── export_pdf.py          # Headless Chrome/Edge PDF exporter
```

---

## Installation

### Quick Install (Universal `skills` CLI)
Works across Antigravity, Claude Code, Codex, Cursor, and more via [skills.sh](https://skills.sh/):
```bash
npx skills add Anshyll07/notes-maker-skill
```

---

### 1. Antigravity
**Option A — Plugin (recommended):**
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

### 2. Claude (Claude Desktop, claude.ai & Claude Code)
**Claude Desktop — Plugins Section (1-Click Plugin Zip Upload):**
1. Download [`inkpad-plugin.zip`](https://github.com/Anshyll07/notes-maker-skill/releases/latest/download/inkpad-plugin.zip) from the latest GitHub Release (contains `.claude-plugin/plugin.json` + `skills/inkpad/` at root).
2. Open **Plugins → Upload local plugin** (or **Customize → Plugins → Upload**) and select `inkpad-plugin.zip`.

**Claude Desktop / claude.ai — Skills Section (1-Click Skill Zip Upload):**
1. Download [`inkpad-skill.zip`](https://github.com/Anshyll07/notes-maker-skill/releases/latest/download/inkpad-skill.zip) from the latest GitHub Release.
2. Open **Settings → Capabilities → Skills → Upload skill** and select `inkpad-skill.zip`.

**Claude Code CLI:**
```bash
git clone https://github.com/Anshyll07/notes-maker-skill.git
claude plugin add ./notes-maker-skill
```
Or install only the skill to `~/.claude/skills/inkpad`:
- **macOS / Linux**: `cp -r notes-maker-skill/skills/inkpad ~/.claude/skills/inkpad`
- **Windows (PowerShell)**: `Copy-Item -Recurse notes-maker-skill\skills\inkpad "$env:USERPROFILE\.claude\skills\inkpad"`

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

## Validating & Exporting Notes to PDF

```bash
python skills/inkpad/scripts/check_notes.py my-notes.html
python skills/inkpad/scripts/export_pdf.py my-notes.html my-notes.pdf
```
