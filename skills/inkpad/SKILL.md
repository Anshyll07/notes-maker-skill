---
name: inkpad
description: >-
  Generate polished, offline self-contained A4 handwritten study notes, plans, formula sheets, chemistry reaction maps, and code notebooks in HTML/PDF.
  Uses Caveat (bold) headings with Patrick Hand body text, semantic subject/phase colors, fixed A4 pages with grid/dots/ruled paper textures, structured visual components (calendar grids, timetable rows, proportion bars, topic chips, step-flow arrows, error logs, checkbox lists, labelled SVG diagrams, KaTeX/mhchem, code cards), Node/base64 offline bundling (scripts/build.py), and Playwright PDF export + quality verification (scripts/export_pdf.py).
  Use whenever the user asks for handwritten notes, study plans, formula sheets, revision guides, chemistry maps, math notes, or code study notebooks.
---

# InkPad (`inkpad`)

Generate crisp, print-ready A4 handwritten notes from `assets/template.html`, compile them into zero-CDN self-contained HTML with `scripts/build.py`, and export + visually verify A4 PDFs with `scripts/export_pdf.py`.

Browse the reference documents in `examples/` (`example1.html`, `expample2.html`, `example3.html`, `example4.html`, `example5.html`) for full multi-page compositions.

---

## 1. Design Rules (Required)

- **Colour encodes meaning, never decoration.** Assign one colour per subject (`--math` `#1d4ed8`, `--phy` `#0e7490`, `--chem` `#15803d`) and distinct colours for phases/stages (`--p1` violet, `--p2` rose, `--p3` amber) with solid, 10–15% tint (`*-bg`), and border (`*-bd`) variants.
- **Prefer structured visuals over plain tables or bullets** whenever the content has that shape (calendar grid, timetable strip, stacked proportion bar, topic chips, step-flow arrows, weekly rhythm cards).
- **One memorable element per document** (e.g., a 60-day calendar, a diazonium reaction wheel, or a labelled physics diagram); keep everything else quiet.
- **Typography**: Headings (`h1, h2, h3`) in **`Caveat`** (bold), body text in **`Patrick Hand`**, minimum body size **`16px–17px`** (never shrink body text to tiny print to squeeze content).
- **Include a blank, printable practice area** (e.g., `.log` error-log table, `.chk` checkbox list, or `.ruled` writing space) whenever notes are for studying.

---

## 2. Component Markup Snippets

### Fixed A4 Page & Paper Textures
```html
<section class="page grid"> <!-- or .dots, .ruled -->
  ...
  <div class="pn">1 / 3</div>
</section>
```

### Header, Squiggle Underline & Rotated Stamp
```html
<div class="hd">
  <div style="width:150mm">
    <h1>60 Days to JEE</h1>
    <svg class="und" viewBox="0 0 300 12" preserveAspectRatio="none">
      <path d="M2 8 C40 2,80 12,130 6 S220 2,298 7" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
    </svg>
    <p class="sub">Concise subtitle explaining scope.</p>
  </div>
  <div class="stamp">Day<b>1-60</b>go!</div>
</div>
```

### Cards, Callouts & Enclosing Frames
```html
<div class="card t">Offset-shadow card</div>
<div class="card tip">...</div> <!-- or .warn, .bad, .good -->
<div class="note info"><b class="t">Info</b>Definition text</div> <!-- or .good, .warn, .tip, .trap -->
<span class="fb1">box</span> <span class="fc1">circle</span>
<div class="cloud sm"><svg viewBox="8 -14 240 92" preserveAspectRatio="none"><path d="M50 64a22 22 0 0 1-4-42 30 30 0 0 1 56-12 30 30 0 0 1 58 2 28 28 0 0 1 52 14 24 24 0 0 1-6 40z" fill="rgba(233,213,255,.55)" stroke="#7c3aed" stroke-width="2.4" stroke-linejoin="round"/></svg><span>cloud</span></div>
```

### Highlights
```html
<mark class="hy">yellow</mark> <mark class="hg">green</mark> <mark class="hb">blue</mark> <mark class="hp">pink</mark> <mark class="ho">orange</mark>
```

### Calendar Grid & Legend
```html
<div class="card t">
  <div class="cal">
    <div class="dh">M</div><div class="dh">T</div>...<div class="dh">S</div>
    <div class="c p1">1</div><div class="c p1 mock">7</div><div class="c p3 rest">58</div>
  </div>
  <div class="leg">
    <span><i class="sw p1"></i>Phase 1</span>
    <span><i class="sw" style="border-radius:50%;background:var(--red);border-color:var(--red);width:9px;height:9px"></i>Mock</span>
  </div>
</div>
```

### Timetable Rows & Stacked Proportion Bar
```html
<div class="tt">
  <div class="tr math"><span class="tm">6:30</span><span class="tl">Maths: chapter + Qs</span><span class="th">2.5 h</span></div>
  <div class="tr off"><span class="tm">9:00</span><span class="tl">Break</span><span class="th"></span></div>
</div>
<div class="bar">
  <div style="width:35%;background:var(--math)">Maths</div>
  <div style="width:35%;background:var(--phy)">Physics</div>
  <div style="width:30%;background:var(--chem)">Chem</div>
</div>
```

### Phase Pill, Topic Chips & Week Map
```html
<h2><span class="pill" style="background:var(--p1)">Phase 1</span> Fix &amp; Fill</h2>
<div class="wc math"><span class="chip math">Limits</span><i>Integration</i></div>
```

### Step-Flow Boxes with Hand-Drawn Arrows
```html
<div class="flow">
  <div class="fs"><b>1</b>Skim theory</div>
  <svg class="arr" viewBox="0 0 40 16"><path d="M2 9 C12 3, 24 13, 36 8 M30 3 L37 8 L30 13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <div class="fs"><b>2</b>Solve examples</div>
</div>
```

### Printable Error Log & Checkbox List
```html
<div class="log">
  <div class="lh"><span>Question / chapter</span><span>Why wrong</span><span>Fix + date</span></div>
  <div class="lr"><span></span><span></span><span></span></div>
</div>
<div class="chk"><span><i class="box"></i>Chapters done</span><span><i class="box"></i>Mock analysed</span></div>
```

### Math, Chemistry, Labelled SVG Figures & Code Cards
- Write inline math as `$...$` and display math as `$$...$$` (including `\ce{...}` via `mhchem`). `scripts/build.py` pre-renders every formula via Node `katex.renderToString`.
- Use `.eq1` / `.eqs` / `.fm` for boxed equation cards, `.rx` with `.tag` for reaction lists, `.tbl` for compact tables, and `<figure class="fig"><svg class="sv" ...>...</svg><figcaption>...</figcaption></figure>` with the template's `#ah-*` markers.
- Code card:
```html
<div class="code">
  <div class="code-h"><span>newton.py</span><span style="font-size:17px;color:var(--soft)">Python</span></div>
  <pre><span class="kw">def</span> <span class="fn">newton</span>(f, df, x, tol=<span class="nu">1e-8</span>): ...</pre>
  <div class="code-n"><mark class="hy">Idea:</mark> follow the tangent line.</div>
</div>
```

---

## 3. Offline Build, PDF Export & Quality Gate (Required)

1. **Pre-render math & embed offline fonts** (Patrick Hand, Caveat, optional JetBrains Mono, and only used KaTeX fonts):
   ```bash
   python skills/inkpad/scripts/build.py notes.html
   ```
   *(Requires `npm install` inside `skills/inkpad/` once to populate `node_modules/`.)*

2. **Export PDF & screenshot every `.page` with Playwright**:
   ```bash
   python skills/inkpad/scripts/export_pdf.py notes.html notes.pdf --screenshots ./shots
   ```
   `export_pdf.py` uses Playwright Chromium (`prefer_css_page_size=True`, `print_background=True`, waiting for `document.fonts.ready`) and prints `scrollHeight/clientHeight`, fill %, and PDF page count.

3. **Mandatory Quality Gate before finishing**:
   - **Open and inspect every `page_*.png` screenshot** visually—check alignment, contrast, SVGs, math rendering, and margins.
   - **Verify zero overflow**: every `.page` must have `scrollHeight == clientHeight` (`overflowPx == 0`).
   - **Verify page fullness**: no `.page` should be more than ~15% empty (`fill >= 85%`). Adjust font size (`16px–17px+`), padding, or row heights until pages are full without clipping.
   - **Verify PDF page count** equals the exact number of `.page` sections.
