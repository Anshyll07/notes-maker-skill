---
name: inkpad
description: >-
  Generate handwritten-style study notes, formula sheets, code notebooks, and chemistry/math notes using InkPad's features.
  Provides Patrick Hand as the default handwriting font (plus English, Hindi, and Chinese handwriting fonts), InkPad ink and low-opacity pastel highlight colors, paper styles (blank, ruled, grid, dots, cornell), page presets (A4, Landscape, Letter, 16:9, Square), light/dark notebook mode, boxes, cloud/circle/box frames, Lucide SVG icons, tables, code blocks, KaTeX math, mhchem & SmilesDrawer chemistry, Rough.js/Mermaid diagrams, validation, and PDF export.
  Use whenever the user asks for handwritten notes, study notes, formula sheets, chemistry reactions, math notes, or code study notebooks.
---

# InkPad (`inkpad`)

Generate self-contained, print-ready handwritten notes in HTML/CSS using **InkPad's** features. **You decide the layout, typography scale, spacing, and visual design**—this skill defines only how to use the app's capabilities properly.

Start from `assets/template.html` (which preloads `Patrick Hand`, Hindi/Chinese fonts, `JetBrains Mono`, **KaTeX + `mhchem`**, **SmilesDrawer**, **Rough.js**, and **Mermaid**) or embed its setup directly in a standalone HTML file.

---

## InkPad Capabilities & Primitives

- **Default Font, Multilingual & Ink**:
  - Default font: `'Patrick Hand', 'Kalam', 'Hindi Type', 'Liu Jian Mao Cao', cursive, sans-serif`.
  - Hindi & Chinese fonts: `.font-hindi` (`Kalam` / `Hindi Type` / `Kruti Dev` in `assets/fonts/`), `.font-chinese` (`Liu Jian Mao Cao`).
  - Other English InkPad Google fonts: `Caveat`, `Architects Daughter`, `Indie Flower`, `Shadows Into Light`, `Homemade Apple`, `Permanent Marker`, `Amatic SC`, `Covered By Your Grace`, `Rock Salt`, `Reenie Beanie`, `Dancing Script`, `Pacifico`, `Sacramento`, `Satisfy`, `Allura`, `Great Vibes`, `Julee`, `Yellowtail`, `Courgette`, `Bad Script`, `Marck Script`, `Neucha`, `Handlee`, `Schoolbell`, `Just Another Hand`, `Waiting for the Sunrise`, `Gochi Hand`, `Coming Soon`, `Crafty Girls`, `Annie Use Your Telescope`, `Sue Ellen Francisco`, `Dawning of a New Day`, `Give You Glory`, `Over the Rainbow`, `Swanky and Moo Moo`, `Walter Turncoat`, `Zeyada`.
  - Default ink: `#1c1917`. Palette: Blue `#1e40af`, Red `#dc2626`, Green `#16a34a`, Purple `#7c3aed`, Orange `#ea580c`, Cyan `#0284c7`, Gray `#57534e`.

- **Page Presets & Dark Mode**:
  - `.page` (A4 portrait default), `.page-a4-landscape`, `.page-letter`, `.page-16-9`, `.page-square`.
  - Add `.theme-dark` on `<body>` (or a `.page`) for chalkboard dark-notebook mode.

- **Paper Styles** (on `.page`):
  - `paper-blank`, `paper-ruled`, `paper-grid`, `paper-dots`, `paper-cornell`.

- **Low-Opacity Pastel Highlights** (`0.25–0.45` opacity so ink remains readable):
  - `<mark class="hl-y">` (`#fef08a`), `hl-g` (`#bbf7d0`), `hl-b` (`#bae6fd`), `hl-pk` (`#fbcfe8`), `hl-o` (`#fed7aa`), `hl-p` (`#e9d5ff`).

- **Boxes, Enclosing Frames & Dividers**:
  - `.note-box` (`.info`, `.success`, `.warning`, `.tip`, `.trap` or custom border/fill).
  - Enclosing frames: `.frame-box`, `.frame-circle`, `.frame-cloud`.
  - Dividers: `<hr class="dotted-sep">` and SVG arrows.

- **Icons (Lucide Vector SVGs)**:
  - Inline `24×24` SVGs (`fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"`).

- **Tables & Code Blocks**:
  - `.ink-table` for bordered tables.
  - `.code-card` (`JetBrains Mono` inside `<pre><code>`, optional `.code-header` and `.code-note`).

- **Math Formulas (KaTeX)**:
  - Render all variables, subscripts, superscripts, fractions, radicals, and equations via KaTeX (`$...$` inline, `$$...$$` display). Never leave raw `_`, `^`, `\frac`, or `\sqrt` in prose.

- **Chemistry Reactions & Organic Structures (`mhchem` + `SmilesDrawer`)**:
  - Balanced equations & conditions: `\ce{...}` inside `$...$` or `$$...$$` (`->[\Delta][\text{cat.}]`, `<=>`, `^`, `v`, charges).
  - Skeletal organic structures: `<svg data-smiles="CC(=O)Oc1ccccc1C(=O)O" width="220" height="160"></svg>` auto-renders via SmilesDrawer v2.

- **Hand-Drawn Diagrams & Plots (`Mermaid` + `Rough.js`)**:
  - Flowcharts / mind maps: `<pre class="mermaid">...</pre>` auto-renders with `look: 'handDrawn'`.
  - Custom sketchy geometry / function plots: `window.rough` (`rough.svg(svgEl)`).

---

## Validation & PDF Export

1. Check for unrendered math leaks, unbalanced `$`, or empty pages:
   ```bash
   python skills/inkpad/scripts/check_notes.py <input.html>
   ```
2. Export A4/print PDF locally via headless Chrome/Edge:
   ```bash
   python skills/inkpad/scripts/export_pdf.py <input.html> [output.pdf]
   ```
