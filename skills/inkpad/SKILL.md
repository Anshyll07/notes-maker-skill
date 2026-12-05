---
name: inkpad
description: >-
  Generate handwritten-style A4 study notes, formula sheets, code notebooks, and chemistry/math notes using InkPad's features.
  Provides Patrick Hand as the default handwriting font, InkPad ink and low-opacity pastel highlight colors, paper styles (blank, ruled, grid, dots, cornell), boxes, cloud/circle/box frames, Lucide SVG icons, tables, code blocks, KaTeX math, mhchem chemistry reactions, and PDF export.
  Use whenever the user asks for handwritten notes, study notes, formula sheets, chemistry reactions, math notes, or code study notebooks.
---

# InkPad (`inkpad`)

Generate self-contained, print-ready A4 handwritten notes in HTML/CSS using **InkPad's** features. **You decide the layout, typography scale, spacing, and visual design**—this skill defines only how to use the app's capabilities properly.

Start from `assets/template.html` (which preloads `Patrick Hand`, `JetBrains Mono`, **KaTeX**, and **KaTeX `mhchem`**) or embed its setup directly in a standalone HTML file.

---

## InkPad Capabilities & Primitives

- **Default Font & Ink**:
  - Default font: `'Patrick Hand', cursive, sans-serif`.
  - Other available InkPad Google handwriting fonts (if needed): `Caveat`, `Architects Daughter`, `Indie Flower`, `Shadows Into Light`, `Homemade Apple`, `Permanent Marker`, `Amatic SC`, `Covered By Your Grace`, `Rock Salt`, `Reenie Beanie`, `Dancing Script`, `Pacifico`, `Sacramento`, `Satisfy`, `Allura`, `Great Vibes`, `Julee`, `Yellowtail`, `Courgette`, `Bad Script`, `Marck Script`, `Neucha`, `Handlee`, `Schoolbell`, `Just Another Hand`, `Waiting for the Sunrise`, `Gochi Hand`, `Coming Soon`, `Crafty Girls`, `Annie Use Your Telescope`, `Sue Ellen Francisco`, `Dawning of a New Day`, `Give You Glory`, `Over the Rainbow`, `Swanky and Moo Moo`, `Walter Turncoat`, `Zeyada`.
  - Default ink: `#1c1917`. Ink palette: Blue `#1e40af`, Red `#dc2626`, Green `#16a34a`, Purple `#7c3aed`, Orange `#ea580c`, Cyan `#0284c7`, Gray `#57534e`.

- **Paper Styles** (apply class to `.page`):
  - `paper-blank` (white), `paper-ruled` (`28px` lines `#e5dfd5` + `75px` rose margin `#f43f5e`), `paper-grid` (`20px` quad `#e7e2d9`), `paper-dots` (`20px` dot grid `#b8aea2`), `paper-cornell`.

- **Low-Opacity Pastel Highlights** (`0.25–0.45` opacity so ink remains readable):
  - `<mark class="hl-y">` (`#fef08a`), `hl-g` (`#bbf7d0`), `hl-b` (`#bae6fd`), `hl-pk` (`#fbcfe8`), `hl-o` (`#fed7aa`), `hl-p` (`#e9d5ff`).

- **Boxes, Enclosing Frames & Dividers**:
  - Callout boxes: `.note-box` (supports `.info`, `.success`, `.warning`, `.tip`, `.trap` or custom border/low-opacity fill).
  - Enclosing frames ("Cover in Box"): `.frame-box`, `.frame-circle`, or an SVG `.frame-cloud` wrapper.
  - Dividers & arrows: `<hr class="dotted-sep">` and inline SVG arrows/connectors.

- **Icons (Lucide Vector SVGs)**:
  - Embed inline `24×24` Lucide-style SVGs (`fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"`).

- **Tables**:
  - `.ink-table` renders crisp `#1c1917` bordered cells with handwritten text.

- **Math Formulas (KaTeX)**:
  - Render **all** math variables, subscripts, superscripts, fractions, radicals, and equations via KaTeX (`$...$` inline, `$$...$$` display). Never leave raw `_`, `^`, `\frac`, or `\sqrt` unrendered in prose.

- **Chemistry Reactions & Diagrams (`mhchem` + SVG)**:
  - Use `\ce{...}` inside `$...$` or `$$...$$`:
    - States & arrows: `$$\ce{2Na(s) + 2H2O(l) -> 2NaOH(aq) + H2(g) ^}$$`, precipitate `v`, equilibrium `<=>`.
    - Conditions above/below arrows: `$$\ce{CH3CH2OH ->[\text{conc. }\ce{H2SO4}][443\text{ K}] CH2=CH2 + H2O}$$`.
    - Charges & isotopes: `$\ce{SO4^{2-}}$`, `$\ce{^{235}_{92}U}$`.
  - Draw structural rings, mechanisms, or apparatus with clean inline `<svg>` when needed.

- **Code Blocks**:
  - Use `.code-card` (monospace `'JetBrains Mono', monospace` inside `<pre><code>`, optional `.code-header` and `.code-note` for handwritten annotations).

---

## Output & PDF Export

- Write a standalone `.html` file (or output full HTML in chat-only environments).
- Use `break-inside: avoid` on boxes, tables, and code cards so A4 printing stays clean.
- To export PDF locally:
  ```bash
  python scripts/export_pdf.py <input.html> [output.pdf]
  ```
