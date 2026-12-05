r"""
Build a self-contained, offline InkPad HTML file:
  - Strips CDN tags marked with <!-- @inkpad-cdn --> ... <!-- @inkpad-cdn-end -->
  - Pre-renders all $$...$$ and $...$ math/chemistry expressions using Node + KaTeX (with mhchem)
  - Base64-embeds Patrick Hand, Caveat (600 & 700), optional JetBrains Mono, and only the KaTeX woff2 fonts actually used

Usage:
    python build.py <input.html> [output.html]
"""
from __future__ import annotations

import base64
import html as html_lib
import json
import re
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
NODE_MODULES = SKILL_DIR / "node_modules"

SKIP_REGION_RE = re.compile(
    r"(<(?:script|style|pre|code|svg|title)\b[^>]*>.*?</(?:script|style|pre|code|svg|title)>)",
    re.I | re.S,
)
CDN_BLOCK_RE = re.compile(r"<!--\s*@inkpad-cdn\s*-->.*?<!--\s*@inkpad-cdn-end\s*-->", re.S)
MATH_RE = re.compile(r"(\$\$(.+?)\$\$|\$([^$\n]+?)\$)", re.S)


def b64_font_face(family: str, path: Path, weight: int = 400, style: str = "normal") -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return (
        f"@font-face{{font-family:'{family}';"
        f"src:url(data:font/woff2;base64,{data}) format('woff2');"
        f"font-weight:{weight};font-style:{style}}}"
    )


def build_font_css(html_text: str, katex_rendered_all: str) -> tuple[str, str]:
    """Return (app_fonts_css, katex_css_with_used_fonts)."""
    faces: list[str] = []

    patrick = NODE_MODULES / "@fontsource/patrick-hand/files/patrick-hand-latin-400-normal.woff2"
    caveat_700 = NODE_MODULES / "@fontsource/caveat/files/caveat-latin-700-normal.woff2"
    caveat_600 = NODE_MODULES / "@fontsource/caveat/files/caveat-latin-600-normal.woff2"

    for fam, p, w in [
        ("Patrick Hand", patrick, 400),
        ("Caveat", caveat_700, 700),
        ("Caveat", caveat_600, 600),
    ]:
        if p.exists():
            faces.append(b64_font_face(fam, p, w, "normal"))

    if "JetBrains Mono" in html_text or 'class="code"' in html_text or "<pre" in html_text:
        jb_400 = NODE_MODULES / "@fontsource/jetbrains-mono/files/jetbrains-mono-latin-400-normal.woff2"
        jb_600 = NODE_MODULES / "@fontsource/jetbrains-mono/files/jetbrains-mono-latin-600-normal.woff2"
        if jb_400.exists():
            faces.append(b64_font_face("JetBrains Mono", jb_400, 400, "normal"))
        if jb_600.exists():
            faces.append(b64_font_face("JetBrains Mono", jb_600, 600, "normal"))

    app_fonts_css = "\n".join(faces)

    # KaTeX CSS + only the fonts actually used
    katex_css = ""
    if katex_rendered_all or 'class="katex"' in html_text:
        raw_katex_css = (NODE_MODULES / "katex/dist/katex.min.css").read_text(encoding="utf-8")
        katex_body_css = re.sub(r"@font-face\{[^}]+\}", "", raw_katex_css)

        katex_fonts_dir = NODE_MODULES / "katex/dist/fonts"
        katex_faces: list[str] = []
        core_katex_fonts = [
            ("KaTeX_Main", "KaTeX_Main-Bold.woff2", 700, "normal"),
            ("KaTeX_Main", "KaTeX_Main-Italic.woff2", 400, "italic"),
            ("KaTeX_Main", "KaTeX_Main-Regular.woff2", 400, "normal"),
            ("KaTeX_Math", "KaTeX_Math-Italic.woff2", 400, "italic"),
            ("KaTeX_Size1", "KaTeX_Size1-Regular.woff2", 400, "normal"),
            ("KaTeX_Size2", "KaTeX_Size2-Regular.woff2", 400, "normal"),
        ]
        # Include additional KaTeX faces only if rendered markup references them
        combined = katex_rendered_all + html_text
        if "size3" in combined:
            core_katex_fonts.append(("KaTeX_Size3", "KaTeX_Size3-Regular.woff2", 400, "normal"))
        if "size4" in combined:
            core_katex_fonts.append(("KaTeX_Size4", "KaTeX_Size4-Regular.woff2", 400, "normal"))
        if "amsrm" in combined or "mathbb" in combined:
            core_katex_fonts.append(("KaTeX_AMS", "KaTeX_AMS-Regular.woff2", 400, "normal"))
        if "texttt" in combined or "mathtt" in combined:
            core_katex_fonts.append(("KaTeX_Typewriter", "KaTeX_Typewriter-Regular.woff2", 400, "normal"))

        for fam, fname, w, st in core_katex_fonts:
            fp = katex_fonts_dir / fname
            if fp.exists():
                katex_faces.append(b64_font_face(fam, fp, w, st))

        katex_css = katex_body_css + "\n" + "".join(katex_faces)

    return app_fonts_css, katex_css


def prerender_math(html_text: str) -> tuple[str, int, str]:
    """Replace $...$ and $$...$$ outside skip regions using Node katex.renderToString."""
    items: list[dict[str, object]] = []
    segments = SKIP_REGION_RE.split(html_text)
    new_segments: list[str] = []

    for idx, seg in enumerate(segments):
        if idx % 2 == 1:
            # Skip region (<script>, <style>, <pre>, <code>, <svg>, <title>)
            new_segments.append(seg)
            continue

        def collect_math(m: re.Match[str]) -> str:
            display = m.group(2) is not None
            raw_tex = m.group(2) if display else m.group(3)
            tex = html_lib.unescape(raw_tex).strip()
            token = f"___INKPAD_KATEX_{len(items)}___"
            items.append({"tex": tex, "displayMode": display})
            return token

        new_segments.append(MATH_RE.sub(collect_math, seg))

    if not items:
        return "".join(new_segments), 0, ""

    katex_path = (NODE_MODULES / "katex").resolve().as_posix()
    mhchem_path = (NODE_MODULES / "katex/dist/contrib/mhchem.js").resolve().as_posix()
    node_script = (
        f"const katex = require({json.dumps(katex_path)});"
        f"require({json.dumps(mhchem_path)});"
        "const fs = require('fs');"
        "const items = JSON.parse(fs.readFileSync(0, 'utf8'));"
        "const out = items.map(it => katex.renderToString(it.tex, { displayMode: it.displayMode, throwOnError: false }));"
        "process.stdout.write(JSON.stringify(out));"
    )
    proc = subprocess.run(
        ["node", "-e", node_script],
        input=json.dumps(items),
        text=True,
        capture_output=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        raise RuntimeError(f"KaTeX Node render failed:\n{proc.stderr}")

    rendered_list: list[str] = json.loads(proc.stdout)
    out_html = "".join(new_segments)
    for i, rendered in enumerate(rendered_list):
        out_html = out_html.replace(f"___INKPAD_KATEX_{i}___", rendered, 1)

    return out_html, len(rendered_list), "".join(rendered_list)


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python build.py <input.html> [output.html]")
        return 1

    in_path = Path(sys.argv[1]).resolve()
    if not in_path.exists():
        print(f"Error: Input file not found: {in_path}")
        return 1

    if not (NODE_MODULES / "katex").exists():
        print(f"Error: node_modules missing in {SKILL_DIR}. Run 'npm install' inside {SKILL_DIR}.")
        return 1

    out_path = Path(sys.argv[2]).resolve() if len(sys.argv) >= 3 else in_path
    raw_html = in_path.read_text(encoding="utf-8")

    # 1. Strip CDN tags
    cleaned = CDN_BLOCK_RE.sub("", raw_html)

    # 2. Pre-render math with Node KaTeX + mhchem
    rendered_html, math_count, rendered_math_blob = prerender_math(cleaned)

    # 3. Embed base64 fonts & KaTeX CSS
    fonts_css, katex_css = build_font_css(rendered_html, rendered_math_blob)

    if '<style id="inkpad-fonts">' in rendered_html:
        rendered_html = re.sub(
            r'<style id="inkpad-fonts">.*?</style>',
            lambda _: f'<style id="inkpad-fonts">\n{fonts_css}\n</style>',
            rendered_html,
            count=1,
            flags=re.S,
        )
    else:
        rendered_html = rendered_html.replace("</head>", f"<style>\n{fonts_css}\n</style>\n</head>", 1)

    if '<style id="inkpad-katex">' in rendered_html:
        rendered_html = re.sub(
            r'<style id="inkpad-katex">.*?</style>',
            lambda _: f'<style id="inkpad-katex">\n{katex_css}\n</style>',
            rendered_html,
            count=1,
            flags=re.S,
        )
    elif katex_css:
        rendered_html = rendered_html.replace("</head>", f"<style>\n{katex_css}\n</style>\n</head>", 1)

    out_path.write_text(rendered_html, encoding="utf-8")
    print(f"Built offline HTML: {out_path} ({out_path.stat().st_size:,} bytes, {math_count} formula(s) pre-rendered)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
