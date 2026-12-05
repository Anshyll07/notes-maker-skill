r"""
Validate an InkPad HTML note file for common formatting issues before PDF export:
  - Unbalanced $ / $$ math delimiters
  - Raw unrendered LaTeX commands (\frac, \sqrt, \int, etc.) outside math/code/svg
  - Suspicious plaintext subscripts/superscripts (e.g., m_1, v^2) outside math/code/svg
  - Empty .page sections
Usage:
    python check_notes.py <input.html>
"""
from html.parser import HTMLParser
import re
import sys
from pathlib import Path

RAW_LATEX_RE = re.compile(r"\\(?:frac|sqrt|int|sum|prod|lim|alpha|beta|gamma|theta|lambda|omega|Delta|nabla|times|cdot|implies|iff|ce)\b")
RAW_SUBSUP_RE = re.compile(r"\b[A-Za-z][A-Za-z0-9]*(?:_[0-9A-Za-z]+|\^[0-9\-\(\)]+)")

SKIP_TAGS = {"script", "style", "pre", "code", "svg", "title"}


class NoteAuditor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.page_count = 0
        self.current_page_text = 0
        self.in_page = False
        self.page_depth = 0
        self.empty_pages: list[int] = []
        self.issues: list[str] = []
        self._buf: list[str] = []

    def _flush_buf(self) -> None:
        if not self._buf:
            return
        data = "".join(self._buf)
        self._buf.clear()

        if self.in_page and data.strip():
            self.current_page_text += len(data.strip())
        if any(t in SKIP_TAGS for t in self.stack):
            return
        if not data.strip():
            return

        stripped = re.sub(r"\$\$.*?\$\$", " ", data, flags=re.S)
        stripped = re.sub(r"\$[^$\n]+\$", " ", stripped)

        if "$" in stripped:
            self.issues.append(f"Possible unbalanced '$' delimiter near: {data.strip()[:70]!r}")

        for m in RAW_LATEX_RE.finditer(stripped):
            self.issues.append(f"Raw LaTeX '{m.group(0)}' outside math delimiters near: {data.strip()[:70]!r}")

        for m in RAW_SUBSUP_RE.finditer(stripped):
            self.issues.append(f"Plaintext subscript/superscript '{m.group(0)}' outside math near: {data.strip()[:70]!r}")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._flush_buf()
        self.stack.append(tag)
        attr_map = dict(attrs)
        classes = (attr_map.get("class") or "").split()
        if "page" in classes and not self.in_page:
            self.in_page = True
            self.page_depth = len(self.stack)
            self.page_count += 1
            self.current_page_text = 0
        if self.in_page and tag in {"svg", "pre", "table"}:
            self.current_page_text += 1

    def handle_endtag(self, tag: str) -> None:
        self._flush_buf()
        if self.in_page and len(self.stack) == self.page_depth and tag == self.stack[-1]:
            if self.current_page_text == 0:
                self.empty_pages.append(self.page_count)
            self.in_page = False
        if tag in self.stack:
            while self.stack:
                popped = self.stack.pop()
                if popped == tag:
                    break

    def handle_data(self, data: str) -> None:
        self._buf.append(data)

    def close(self) -> None:
        self._flush_buf()
        super().close()


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python check_notes.py <input.html>")
        return 1

    path = Path(sys.argv[1]).resolve()
    if not path.exists():
        print(f"Error: File not found: {path}")
        return 1

    html = path.read_text(encoding="utf-8")
    auditor = NoteAuditor()
    auditor.feed(html)
    auditor.close()

    if auditor.page_count == 0:
        auditor.issues.append("No '.page' container found.")
    for p in auditor.empty_pages:
        auditor.issues.append(f"Page {p} appears empty.")

    if auditor.issues:
        print(f"Found {len(auditor.issues)} issue(s) in {path.name}:")
        for item in auditor.issues:
            print(f"  - {item}")
        return 1

    print(f"OK: {path.name} ({auditor.page_count} page(s), clean math & structure)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
