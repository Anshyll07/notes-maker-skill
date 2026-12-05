# InkPad Notes Maker Skill (`inkpad`)

A cross-platform AI skill & plugin for generating polished, offline self-contained A4 handwritten study notes, study plans, formula sheets, chemistry reaction maps, and annotated code notebooks.

## Design & Pipeline Features
- **Typography**: Bold **`Caveat`** display headings paired with **`Patrick Hand`** body text (16–17px+) and **`JetBrains Mono`** code cards.
- **Semantic Colour System**: Distinct subject palettes (Maths blue `#1d4ed8`, Physics teal `#0e7490`, Chemistry green `#15803d`) and phase palettes (Violet, Rose, Amber) with solid, 10–15% tint, and border tokens.
- **Fixed A4 Pages & Paper Textures**: `210mm × 297mm` pages with `.grid`, `.dots`, and `.ruled` backgrounds and bottom-right page numbers.
- **Structured Study Components**: `.card` (`.t` offset shadow), `.pill`, `.stamp`, `.chip`, 60-day `.cal` calendar grids, `.tt`/`.tr` timetable strips, `.bar` proportion bars, `.flow` step cards with hand-drawn SVG arrows, printable `.log` error tables, `.chk` checkbox lists, highlights, `.note` callouts, labelled SVG `.fig` diagrams, KaTeX/`mhchem`, and `.code` cards.
- **Offline Self-Contained Build (`scripts/build.py`)**: Pre-renders math/chemistry via Node `katex.renderToString` (`mhchem`) and base64-embeds `Patrick Hand`, `Caveat`, optional `JetBrains Mono`, and only the used KaTeX fonts so output HTML has zero external CDN dependencies.
- **Playwright PDF Export & Quality Gate (`scripts/export_pdf.py`)**: Exports PDFs with `prefer_css_page_size=True` & `print_background=True`, captures per-page PNG screenshots, checks `scrollHeight == clientHeight`, checks page fill (`>= 85%`), and verifies PDF page count equals `.page` count.

---

## Repository Structure

```text
.
├── plugin.json                        # Antigravity plugin manifest
├── .claude-plugin/plugin.json         # Claude Desktop / Code plugin manifest
├── examples/                          # Reference InkPad notes (HTML)
└── skills/
    └── inkpad/
        ├── SKILL.md                   # Skill instructions, design rules & markup snippets
        ├── package.json               # @fontsource/patrick-hand, @fontsource/caveat, @fontsource/jetbrains-mono, katex
        ├── assets/template.html       # Base A4 design-system HTML shell
        ├── examples/                  # Bundled reference HTMLs for standalone skill installs
        └── scripts/
            ├── build.py               # Offline HTML builder (Node KaTeX + base64 fonts)
            └── export_pdf.py          # Playwright Chromium PDF exporter + quality checks
```

---

## Installation & Setup

### 1. Install Dependencies (for offline builds & Playwright PDF export)
```bash
cd skills/inkpad && npm install
pip install playwright && playwright install chromium
```

### 2. Add to Your AI Agent
- **Universal (`skills.sh`)**:
  ```bash
  npx skills add Anshyll07/notes-maker-skill
  ```
- **Antigravity**:
  ```powershell
  git clone https://github.com/Anshyll07/notes-maker-skill.git "$env:USERPROFILE\.gemini\config\plugins\inkpad"
  ```
  *(macOS/Linux: `~/.gemini/config/plugins/inkpad`)*
- **Claude Desktop (Plugins Upload)**:
  Download `inkpad-plugin.zip` from [Releases](https://github.com/Anshyll07/notes-maker-skill/releases) and upload in **Plugins → Upload local plugin**.
- **Claude Code / Codex CLI**:
  Copy `skills/inkpad/` into `~/.claude/skills/inkpad` or `~/.codex/skills/inkpad` (or run `claude plugin add ./notes-maker-skill`).

---

## Usage

```bash
python skills/inkpad/scripts/build.py notes.html
python skills/inkpad/scripts/export_pdf.py notes.html notes.pdf --screenshots ./shots
```
