r"""
Export an InkPad HTML note file to PDF and run the layout quality check.
Uses Playwright Chromium (prefer_css_page_size=True, print_background=True, waits for document.fonts.ready).
Falls back to system Chrome/Edge headless only if Playwright is unavailable.

Usage:
    python export_pdf.py <input.html> [output.pdf] [--screenshots <dir>]
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def count_pdf_pages(pdf_path: Path) -> int:
    try:
        import pymupdf
        with pymupdf.open(pdf_path) as doc:
            return doc.page_count
    except Exception:
        try:
            import fitz
            with fitz.open(pdf_path) as doc:
                return doc.page_count
        except Exception:
            data = pdf_path.read_bytes()
            return max(0, data.count(b"/Type /Page") - data.count(b"/Type /Pages"))


def find_system_browser() -> str | None:
    candidates = [
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("msedge"),
        shutil.which("chromium"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for path in candidates:
        if path and os.path.exists(path):
            return path
    return None


def export_with_playwright(html_path: Path, pdf_path: Path, screenshots_dir: Path | None) -> int:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            page = browser.new_page(viewport={"width": 1000, "height": 1400}, device_scale_factor=2)
            page.goto(html_path.as_uri(), wait_until="load")
            page.evaluate("() => document.fonts.ready")

            # Quality gate metrics on every .page
            metrics = page.evaluate(
                """() => {
                    const pages = Array.from(document.querySelectorAll('.page'));
                    return pages.map((pg, idx) => {
                        const rect = pg.getBoundingClientRect();
                        const style = getComputedStyle(pg);
                        const padTop = parseFloat(style.paddingTop) || 0;
                        const padBot = parseFloat(style.paddingBottom) || 0;
                        const innerH = Math.max(1, pg.clientHeight - padTop - padBot);

                        let maxBottom = rect.top + padTop;
                        for (const child of pg.children) {
                            if (child.classList && child.classList.contains('pn')) continue;
                            const cr = child.getBoundingClientRect();
                            if (cr.height > 0 && cr.bottom > maxBottom) maxBottom = cr.bottom;
                        }
                        const usedH = Math.max(0, maxBottom - (rect.top + padTop));
                        const fillPct = Math.min(100, Math.round((usedH / innerH) * 1000) / 10);

                        return {
                            index: idx + 1,
                            scrollHeight: pg.scrollHeight,
                            clientHeight: pg.clientHeight,
                            overflowPx: pg.scrollHeight - pg.clientHeight,
                            fillPct
                        };
                    });
                }"""
            )

            if screenshots_dir is not None:
                screenshots_dir.mkdir(parents=True, exist_ok=True)
                locators = page.locator(".page")
                for i in range(locators.count()):
                    shot_path = screenshots_dir / f"page_{i + 1}.png"
                    locators.nth(i).screenshot(path=str(shot_path))
                    print(f"Screenshot: {shot_path}")

            page.pdf(
                path=str(pdf_path),
                prefer_css_page_size=True,
                print_background=True,
            )
        finally:
            browser.close()

    pdf_pages = count_pdf_pages(pdf_path)
    section_count = len(metrics)
    print(f"Exported PDF: {pdf_path} ({pdf_pages} PDF page(s) for {section_count} .page section(s))")

    has_issue = False
    for m in metrics:
        status = "OK"
        notes: list[str] = []
        if m["overflowPx"] > 0:
            status = "OVERFLOW"
            notes.append(f"scrollHeight={m['scrollHeight']} > clientHeight={m['clientHeight']} (+{m['overflowPx']}px)")
            has_issue = True
        if m["fillPct"] < 85.0:
            if status == "OK":
                status = "SPARSE"
            notes.append(f"fill={m['fillPct']}% (<85%, >15% empty)")
        msg = f"  Page {m['index']}: [{status}] scroll={m['scrollHeight']}/{m['clientHeight']}px, fill={m['fillPct']}%"
        if notes:
            msg += " — " + "; ".join(notes)
        print(msg)

    if section_count > 0 and pdf_pages != section_count:
        print(f"Warning: PDF page count ({pdf_pages}) != .page section count ({section_count})!")
        has_issue = True

    return 1 if has_issue else 0


def export_with_system_chrome(html_path: Path, pdf_path: Path) -> int:
    browser = find_system_browser()
    if not browser:
        print("Error: Neither Playwright nor Chrome/Edge was found.")
        return 1

    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=6000",
        f"--print-to-pdf={pdf_path}",
        html_path.as_uri(),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0 or not pdf_path.exists():
        print("PDF export failed:")
        print(result.stderr or result.stdout)
        return 1

    print(f"Exported PDF (fallback Chrome): {pdf_path} ({count_pdf_pages(pdf_path)} page(s))")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Export InkPad HTML notes to PDF with Playwright quality checks.")
    parser.add_argument("input_html", help="Path to HTML file")
    parser.add_argument("output_pdf", nargs="?", help="Optional output PDF path")
    parser.add_argument("--screenshots", help="Directory to save per-page PNG screenshots")
    args = parser.parse_args()

    html_path = Path(args.input_html).resolve()
    if not html_path.exists():
        print(f"Error: Input file not found: {html_path}")
        return 1

    pdf_path = Path(args.output_pdf).resolve() if args.output_pdf else html_path.with_suffix(".pdf")
    screenshots_dir = Path(args.screenshots).resolve() if args.screenshots else None

    try:
        import playwright  # noqa: F401
        return export_with_playwright(html_path, pdf_path, screenshots_dir)
    except ImportError:
        print("Playwright not installed; falling back to system Chrome/Edge.")
        return export_with_system_chrome(html_path, pdf_path)


if __name__ == "__main__":
    raise SystemExit(main())
