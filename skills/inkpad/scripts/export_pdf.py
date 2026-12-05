"""
Export an InkPad-style HTML note file to a crisp A4 PDF using headless Chrome/Edge.
Usage:
    python export_pdf.py <input.html> [output.pdf]
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path


def find_browser() -> str | None:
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


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python export_pdf.py <input.html> [output.pdf]")
        return 1

    html_path = Path(sys.argv[1]).resolve()
    if not html_path.exists():
        print(f"Error: Input file not found: {html_path}")
        return 1

    pdf_path = Path(sys.argv[2]).resolve() if len(sys.argv) >= 3 else html_path.with_suffix(".pdf")
    browser = find_browser()
    if not browser:
        print("Error: Could not find Chrome, Edge, or Chromium installed on this machine.")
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

    print(f"Exported PDF: {pdf_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
