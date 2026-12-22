#!/usr/bin/env python3
"""FrilAI book verification tool (Python standard library only).

Checks implemented:
1. code            - Run chapter Python blocks and verify stdout/markers
2. parity          - Verify ko/en chapter pairing, block counts, code tokens, outputs
3. links           - Verify relative Markdown links and GitHub-style heading anchors
4. pages-syntax    - Flag GitHub Pages-incompatible syntax (```math, $`...`$, alerts)
5. process-content - Flag process artifacts in chapter files
6. glossary        - Verify glossary IDs in standards/TERMINOLOGY.md are non-empty & unique
7. inline-math     - Flag inline $...$ touching quote marks (breaks GitHub math rendering)
"""

from __future__ import annotations

import argparse
import ast
import dataclasses
import io
import math
import os
import re
import string
import subprocess
import sys
import tempfile
import tokenize
import unicodedata
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote

ALL_CHECKS: tuple[str, ...] = (
    "code",
    "parity",
    "links",
    "pages-syntax",
    "process-content",
    "glossary",
    "inline-math",
)

STATIC_CHECKS: tuple[str, ...] = (
    "parity",
    "links",
    "pages-syntax",
    "process-content",
    "glossary",
    "inline-math",
)

CHECK_DESCRIPTIONS: dict[str, str] = {
    "code": "Execute runnable Python blocks in chapters and verify expected output / ci markers",
    "parity": "Verify ko/en chapter mirrors, Python block counts, ci markers, token parity, and expected outputs",
    "links": "Verify relative Markdown links and GitHub-style heading anchors resolve",
    "pages-syntax": "Flag Pages-incompatible syntax (```math, $`...`$, GitHub alert callouts)",
    "process-content": "Flag process artifacts in chapter files (Verification Record, status:, PR/issue refs, placeholders)",
    "glossary": "Verify glossary IDs in standards/TERMINOLOGY.md are non-empty and unique",
    "inline-math": "Flag inline $...$ math directly touching quote marks (ASCII, curly, or CJK)",
}

DEFAULT_TIMEOUT: float = 300.0

PYTHON_FENCE_ALIASES: frozenset[str] = frozenset({"python", "py", "python3"})

INLINE_MATH_QUOTES: frozenset[str] = frozenset(
    {
        '"',
        "'",
        "\u201c",  # “
        "\u201d",  # ”
        "\u2018",  # ‘
        "\u2019",  # ’
        "\u300c",  # 「
        "\u300d",  # 」
    }
)

IMPORT_TO_PACKAGE: dict[str, str] = {
    "sklearn": "scikit-learn",
    "PIL": "pillow",
    "yaml": "pyyaml",
    "cv2": "opencv-python",
    "bs4": "beautifulsoup4",
}

IGNORED_DIRS: frozenset[str] = frozenset(
    {
        ".git",
        ".venv",
        "venv",
        "__pycache__",
        "node_modules",
        ".mypy_cache",
        ".pytest_cache",
    }
)

ALERT_RE = re.compile(
    r"^[ ]{0,3}(?:>[ ]?)+[ \t]*\[!(NOTE|WARNING|TIP|IMPORTANT|CAUTION)\](?:[ \t]*$|\s)",
    re.IGNORECASE,
)
TABLE_SEP_RE = re.compile(
    r"^[ ]{0,3}\|?(?:[ \t]*:?-{3,}:?[ \t]*\|)+[ \t]*:?-{3,}:?[ \t]*\|?[ \t]*$"
)
TABLE_SEP_SINGLE_RE = re.compile(r"^[ ]{0,3}\|[ \t]*:?-{3,}:?[ \t]*\|[ \t]*$")
ASCII_PUNCT = frozenset(string.punctuation)

CI_COMMENT_RE = re.compile(r"^<!--\s*ci\s*:(.*)-->$")
HEADING_RE = re.compile(r"^[ ]{0,3}(#{1,6})(?:[ \t]+(.*?))?[ \t]*$")
HTML_ID_RE = re.compile(r"""<a\b[^>]*\b(?:id|name)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
GENERAL_HTML_ID_RE = re.compile(r"""<[a-zA-Z][^>]*\bid\s*=\s*["']([^"']+)["']""")
REF_DEF_RE = re.compile(r"^[ ]{0,3}\[([^\]]+)\]:[ \t]*(\S+)")
IDENT_DOTTED_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*$")

NUMBER_RE = re.compile(
    r"(?<![A-Za-z0-9_.])[+-]?(?:\d+\.\d+|\d+\.|\.\d+|\d+)(?:[eE][+-]?\d+)?(?![A-Za-z0-9_])"
)

URL_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
BARE_URL_RE = re.compile(r"https?://\S+")
HTML_ENTITY_RE = re.compile(r"&(?:#\d+|#x[0-9A-Fa-f]+|[A-Za-z]+);")

PROCESS_VERIFICATION_RE = re.compile(r"\bVerification\s+Records?\b", re.IGNORECASE)
PROCESS_STATUS_RE = re.compile(r"\bstatus\s*:", re.IGNORECASE)
PROCESS_EXPLICIT_REF_RE = re.compile(
    r"\b(?:PR|pull\s+request|issues?|refs?|fixes|closes|resolves)\s*#\d+\b",
    re.IGNORECASE,
)
PROCESS_BARE_ISSUE_RE = re.compile(r"(?<![A-Za-z0-9_&/])#(?![0-9A-Fa-f]{6}\b)\d+\b")
PROCESS_EN_PHRASES_RE = re.compile(
    r"\b(?:not\s+written\s+yet|not\s+yet\s+written|not\s+yet\s+verified|not\s+verified\s+yet|not\s+yet\s+measured|not\s+measured\s+yet)\b",
    re.IGNORECASE,
)
PROCESS_KO_PHRASES_RE = re.compile(
    r"(?:아직\s*작성되지\s*않|작성\s*예정|아직\s*검증(?:하지|되지)\s*않|아직\s*측정(?:하지|되지)\s*않)"
)

DETAILS_OPEN_RE = re.compile(r"<details\b[^>]*>", re.IGNORECASE)
DETAILS_CLOSE_RE = re.compile(r"</details\s*>", re.IGNORECASE)
FUTURE_IMPORT_RE = re.compile(r"^from\s+__future__\s+import\s+.+$")


@dataclasses.dataclass(frozen=True)
class Diagnostic:
    relpath: str
    line: int
    check: str
    message: str

    def format(self) -> str:
        return f"{self.relpath}:{self.line}: [{self.check}] {self.message}"


@dataclasses.dataclass
class CiDirectives:
    continues: bool = False
    no_output: bool = False
    tolerance: float | None = None
    expect_error: str | None = None
    skip_reason: str | None = None
    localized: bool = False
    raw_line: int | None = None
    errors: list[str] = dataclasses.field(default_factory=list)

    @property
    def is_skipped(self) -> bool:
        return self.skip_reason is not None

    def normalized_markers(self) -> tuple[str, ...]:
        markers: list[str] = []
        if self.continues:
            markers.append("continues")
        if self.no_output:
            markers.append("no-output")
        if self.tolerance is not None:
            markers.append(f"tolerance={self.tolerance:g}")
        if self.expect_error is not None:
            markers.append(f"expect-error={self.expect_error}")
        if self.localized:
            markers.append("localized")
        if self.is_skipped:
            markers.append("skip")
        return tuple(sorted(markers))


@dataclasses.dataclass
class FencedBlock:
    start_line: int  # 1-indexed line of opening fence
    end_line: int  # 1-indexed line of closing fence
    fence_char: str
    fence_len: int
    info: str
    lang: str
    blockquote_depth: int
    lines: list[str]

    @property
    def raw_lang(self) -> str:
        return self.info.split()[0] if self.info else ""

    @property
    def content(self) -> str:
        return "\n".join(self.lines)


@dataclasses.dataclass
class PythonBlock:
    index: int  # 0-based index among python blocks in the chapter
    fence: FencedBlock
    directives: CiDirectives
    expected_output: str | None  # exact expected stdout string, or None
    expected_output_line: int | None
    output_header_error: str | None = None


def read_text_normalized(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")


def relpath_posix(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def is_chapter_file(path: Path, root: Path) -> bool:
    try:
        rel = path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return (
        len(rel.parts) >= 3
        and rel.parts[0] in ("en", "ko")
        and rel.suffix.lower() == ".md"
        and rel.name.lower() != "readme.md"
    )


def chapter_lang(path: Path, root: Path) -> str | None:
    try:
        rel = path.resolve().relative_to(root.resolve())
    except ValueError:
        return None
    if rel.parts and rel.parts[0] in ("en", "ko"):
        return rel.parts[0]
    return None


def discover_markdown_files(root: Path) -> list[Path]:
    result: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORED_DIRS)
        for name in sorted(filenames):
            if name.lower().endswith(".md"):
                result.append(Path(dirpath) / name)
    return result


def discover_chapter_files(root: Path) -> list[Path]:
    return [p for p in discover_markdown_files(root) if is_chapter_file(p, root)]


def _strip_blockquote_prefix(line: str) -> tuple[int, str]:
    depth = 0
    rest = line
    while True:
        m = re.match(r"^[ ]{0,3}>[ ]?(.*)$", rest)
        if not m:
            break
        depth += 1
        rest = m.group(1)
    return depth, rest


def parse_fenced_blocks(lines: list[str]) -> tuple[list[FencedBlock], set[int]]:
    """Parse CommonMark fenced code blocks, supporting nested lengths and blockquotes.

    Returns (blocks, fenced_line_numbers_1_indexed) where fenced_line_numbers includes
    opening fence, body, and closing fence lines.
    """
    blocks: list[FencedBlock] = []
    fenced_lines: set[int] = set()

    in_fence = False
    open_line = 0
    fence_char = ""
    fence_len = 0
    info = ""
    lang = ""
    bq_depth = 0
    body: list[str] = []

    open_re = re.compile(r"^[ ]{0,3}(`{3,}|~{3,})(.*)$")

    for idx, raw_line in enumerate(lines, start=1):
        depth, stripped_bq = _strip_blockquote_prefix(raw_line)
        if not in_fence:
            m = open_re.match(stripped_bq)
            if m:
                marker = m.group(1)
                rest = m.group(2).strip()
                # CommonMark: info string for backtick fence cannot contain backticks
                if marker[0] == "`" and "`" in rest:
                    continue
                in_fence = True
                open_line = idx
                fence_char = marker[0]
                fence_len = len(marker)
                info = rest
                lang = rest.split()[0].lower() if rest else ""
                bq_depth = depth
                body = []
                fenced_lines.add(idx)
        else:
            # If fence started inside a blockquote and blockquote ended, close it
            if bq_depth > 0 and depth < bq_depth:
                blocks.append(
                    FencedBlock(
                        start_line=open_line,
                        end_line=idx - 1,
                        fence_char=fence_char,
                        fence_len=fence_len,
                        info=info,
                        lang=lang,
                        blockquote_depth=bq_depth,
                        lines=body,
                    )
                )
                in_fence = False
                # Re-process current line outside fence
                m = open_re.match(stripped_bq)
                if m:
                    marker = m.group(1)
                    rest = m.group(2).strip()
                    if not (marker[0] == "`" and "`" in rest):
                        in_fence = True
                        open_line = idx
                        fence_char = marker[0]
                        fence_len = len(marker)
                        info = rest
                        lang = rest.split()[0].lower() if rest else ""
                        bq_depth = depth
                        body = []
                        fenced_lines.add(idx)
                continue

            fenced_lines.add(idx)
            # Extract content at fence's blockquote depth
            content_line = raw_line
            for _ in range(bq_depth):
                m_bq = re.match(r"^[ ]{0,3}>[ ]?(.*)$", content_line)
                if m_bq:
                    content_line = m_bq.group(1)
            close_re = re.compile(rf"^[ ]{{0,3}}{re.escape(fence_char)}{{{fence_len},}}[ \t]*$")
            if close_re.match(content_line):
                blocks.append(
                    FencedBlock(
                        start_line=open_line,
                        end_line=idx,
                        fence_char=fence_char,
                        fence_len=fence_len,
                        info=info,
                        lang=lang,
                        blockquote_depth=bq_depth,
                        lines=body,
                    )
                )
                in_fence = False
            else:
                body.append(content_line)

    if in_fence:
        blocks.append(
            FencedBlock(
                start_line=open_line,
                end_line=len(lines),
                fence_char=fence_char,
                fence_len=fence_len,
                info=info,
                lang=lang,
                blockquote_depth=bq_depth,
                lines=body,
            )
        )

    return blocks, fenced_lines


def is_escaped(text: str, pos: int) -> bool:
    backslashes = 0
    i = pos - 1
    while i >= 0 and text[i] == "\\":
        backslashes += 1
        i -= 1
    return (backslashes % 2) == 1


def scan_inline_code_and_github_math(line: str) -> tuple[str, list[tuple[int, int]]]:
    """Scan a Markdown line for CommonMark inline code spans and GitHub $`...`$ math.

    Returns:
      masked_line: copy of `line` with all inline code spans and $`...`$ replaced by spaces
                   (preserving string indices and length).
      github_math_spans: list of (start, end) character offsets of $`...`$ occurrences.
    """
    chars = list(line)
    github_math: list[tuple[int, int]] = []
    n = len(line)
    i = 0

    while i < n:
        if line[i] != "`":
            i += 1
            continue
        # Count run length of backticks starting at i
        run_end = i
        while run_end < n and line[run_end] == "`":
            run_end += 1
        tick_len = run_end - i

        # Find matching closing run of exact length tick_len
        j = run_end
        found_close = -1
        while j < n:
            if line[j] == "`":
                c_end = j
                while c_end < n and line[c_end] == "`":
                    c_end += 1
                if c_end - j == tick_len:
                    found_close = j
                    break
                j = c_end
            else:
                j += 1

        if found_close == -1:
            # No matching closing backticks; literal text
            i = run_end
            continue

        close_end = found_close + tick_len
        # Check if this is GitHub's $`...`$ inline math
        if (
            tick_len == 1
            and i > 0
            and line[i - 1] == "$"
            and not is_escaped(line, i - 1)
            and close_end < n
            and line[close_end] == "$"
        ):
            span_start = i - 1
            span_end = close_end + 1
            github_math.append((span_start, span_end))
            for k in range(span_start, span_end):
                chars[k] = " "
            i = span_end
        else:
            for k in range(i, close_end):
                chars[k] = " "
            i = close_end

    return "".join(chars), github_math


def parse_ci_directives(comment_line: str, line_no: int) -> CiDirectives | None:
    stripped = comment_line.strip()
    m = CI_COMMENT_RE.match(stripped)
    if not m:
        return None

    directives = CiDirectives(raw_line=line_no)
    body = m.group(1).strip()
    if not body:
        directives.errors.append("Empty ci directive comment")
        return directives

    parts = [p.strip() for p in body.split(";")]
    for part in parts:
        if not part:
            directives.errors.append("Empty directive segment in ci comment")
            continue
        if part == "continues":
            directives.continues = True
        elif part == "no-output":
            directives.no_output = True
        elif part == "localized":
            directives.localized = True
        elif part.startswith("tolerance="):
            raw_val = part[len("tolerance=") :].strip()
            try:
                val = float(raw_val)
            except ValueError:
                directives.errors.append(f"Invalid tolerance value: {raw_val!r}")
                continue
            if not math.isfinite(val) or val < 0:
                directives.errors.append(f"Tolerance must be a finite non-negative float: {raw_val!r}")
            else:
                directives.tolerance = val
        elif part.startswith("expect-error="):
            exc = part[len("expect-error=") :].strip()
            if not exc or not IDENT_DOTTED_RE.match(exc):
                directives.errors.append(f"Invalid exception type in expect-error: {exc!r}")
            else:
                directives.expect_error = exc
        elif part == "skip" or part.startswith("skip:"):
            reason = part[len("skip:") :].strip() if part.startswith("skip:") else ""
            if not reason:
                directives.errors.append("Directive 'skip' requires a non-empty reason (use 'skip: <reason>')")
            else:
                directives.skip_reason = reason
        else:
            directives.errors.append(f"Unknown ci directive: {part!r}")

    return directives


def extract_python_blocks(lines: list[str], lang: str | None) -> list[PythonBlock]:
    fences, _ = parse_fenced_blocks(lines)
    fence_by_start: dict[int, FencedBlock] = {f.start_line: f for f in fences if f.blockquote_depth == 0}

    expected_header = None
    wrong_header = None
    if lang == "en":
        expected_header = "**Expected output**"
        wrong_header = "**예상 출력**"
    elif lang == "ko":
        expected_header = "**예상 출력**"
        wrong_header = "**Expected output**"

    valid_headers = {"**Expected output**", "**예상 출력**"}

    py_blocks: list[PythonBlock] = []
    for fence in fences:
        if fence.blockquote_depth != 0 or fence.raw_lang != "python":
            continue

        directives = CiDirectives()
        if fence.start_line >= 2:
            above = lines[fence.start_line - 2]
            parsed = parse_ci_directives(above, fence.start_line - 1)
            if parsed is not None:
                directives = parsed

        # Look for **Expected output** / **예상 출력** followed by ```text fence
        expected_output: str | None = None
        expected_output_line: int | None = None
        output_header_error: str | None = None

        scan = fence.end_line + 1  # 1-indexed
        while scan <= len(lines) and lines[scan - 1].strip() == "":
            scan += 1

        if scan <= len(lines):
            candidate = lines[scan - 1].strip()
            if candidate in valid_headers:
                header_line = scan
                if wrong_header and candidate == wrong_header:
                    output_header_error = (
                        f"Wrong output heading {candidate} for {lang}/ chapter; expected {expected_header}"
                    )
                scan2 = scan + 1
                while scan2 <= len(lines) and lines[scan2 - 1].strip() == "":
                    scan2 += 1
                next_fence = fence_by_start.get(scan2)
                if next_fence is not None and next_fence.lang == "text":
                    expected_output = ("\n".join(next_fence.lines) + "\n") if next_fence.lines else ""
                    expected_output_line = next_fence.start_line
                else:
                    output_header_error = (
                        f"{candidate} at line {header_line} must be followed by a ```text code fence"
                    )

        py_blocks.append(
            PythonBlock(
                index=len(py_blocks),
                fence=fence,
                directives=directives,
                expected_output=expected_output,
                expected_output_line=expected_output_line,
                output_header_error=output_header_error,
            )
        )

    return py_blocks


def _split_numbers(text: str) -> tuple[list[str], list[float]]:
    parts: list[str] = []
    nums: list[float] = []
    last = 0
    for m in NUMBER_RE.finditer(text):
        parts.append(text[last : m.start()])
        nums.append(float(m.group(0)))
        last = m.end()
    parts.append(text[last:])
    return parts, nums


def compare_with_tolerance(expected: str, actual: str, tol: float) -> str | None:
    """Compare expected and actual stdout with absolute tolerance `tol` on numbers.

    Returns None if matching, or a concise diff description on mismatch.
    """
    exp_lines = expected.split("\n")
    act_lines = actual.split("\n")
    if len(exp_lines) != len(act_lines):
        return (
            f"Output line count mismatch (tolerance={tol}): "
            f"expected {len(exp_lines) - 1} line(s), got {len(act_lines) - 1} line(s)"
        )
    for idx, (eline, aline) in enumerate(zip(exp_lines, act_lines), start=1):
        e_parts, e_nums = _split_numbers(eline)
        a_parts, a_nums = _split_numbers(aline)
        if e_parts != a_parts or len(e_nums) != len(a_nums):
            return (
                f"Output text mismatch on line {idx} (tolerance={tol}): "
                f"expected {eline!r}, got {aline!r}"
            )
        for ev, av in zip(e_nums, a_nums):
            if not (math.isfinite(ev) and math.isfinite(av)) or abs(ev - av) > tol:
                return (
                    f"Output numeric mismatch on line {idx} (tolerance={tol}): "
                    f"expected {ev!r}, got {av!r} (diff={abs(ev - av)!r})"
                )
    return None


def _matches_expected_exception(stderr: str, exc_type: str) -> bool:
    if "[ci-prefix-error]" in stderr:
        return False
    if "." in exc_type:
        pattern = re.compile(rf"^{re.escape(exc_type)}(?::.*)?$")
    else:
        pattern = re.compile(rf"^(?:[A-Za-z_][A-Za-z0-9_]*\.)*{re.escape(exc_type)}(?::.*)?$")
    for line in reversed(stderr.splitlines()):
        if not line or line[0].isspace():
            continue
        if pattern.match(line):
            return True
    return False


def _build_continues_script(block: PythonBlock, prefix_blocks: list[PythonBlock]) -> str:
    """Assemble a real top-level .py script combining prefix blocks and target block.

    Prefix stdout is suppressed and prefix exceptions are tagged so they cannot
    falsely satisfy expect-error on the target block. All code lives at module
    top level in a real .py file so ProcessPoolExecutor works on macOS/Windows.
    """
    future_lines: list[str] = []

    def strip_future(code: str) -> str:
        kept: list[str] = []
        for ln in code.split("\n"):
            if FUTURE_IMPORT_RE.match(ln.strip()):
                s = ln.strip()
                if s not in future_lines:
                    future_lines.append(s)
            else:
                kept.append(ln)
        return "\n".join(kept)

    stripped_prefixes = [strip_future(p.fence.content) for p in prefix_blocks]
    stripped_target = strip_future(block.fence.content)

    parts: list[str] = []
    if future_lines:
        parts.append("\n".join(future_lines))
    parts.append(
        "import io as _ci_io, sys as _ci_sys\n"
        "_ci_orig_stdout = _ci_sys.stdout\n"
        "_ci_orig_excepthook = _ci_sys.excepthook\n"
        "def _ci_prefix_hook(_t, _v, _tb):\n"
        "    _ci_sys.stdout = _ci_orig_stdout\n"
        "    _ci_sys.stderr.write(f'[ci-prefix-error] {_t.__name__}: {_v}\\n')\n"
        "    _ci_sys.exit(99)\n"
        "if __name__ == '__main__':\n"
        "    _ci_sys.excepthook = _ci_prefix_hook\n"
        "    _ci_sys.stdout = _ci_io.TextIOWrapper(_ci_io.BytesIO(), encoding='utf-8')\n"
    )
    for pref in stripped_prefixes:
        parts.append(pref)
    parts.append(
        "if __name__ == '__main__':\n"
        "    _ci_sys.stdout = _ci_orig_stdout\n"
        "    _ci_sys.excepthook = _ci_orig_excepthook\n"
    )
    parts.append(stripped_target)
    return "\n\n".join(parts) + "\n"


def _run_python_block(
    block: PythonBlock,
    prefix_blocks: list[PythonBlock],
    timeout: float,
) -> tuple[int, str, str] | None:
    """Run a PythonBlock from a real .py file in a fresh temp dir with PYTHONIOENCODING=utf-8.

    Leaves PYTHONUTF8 unset so missing encoding="utf-8" on open() is not masked on Windows.
    Returns (returncode, stdout, stderr), or None on timeout.
    """
    env = os.environ.copy()
    env.pop("PYTHONUTF8", None)
    env["PYTHONIOENCODING"] = "utf-8"

    with tempfile.TemporaryDirectory(prefix="frilai_ci_") as tmpdir:
        tmp = Path(tmpdir)
        script = tmp / f"block_{block.index + 1}.py"
        if block.directives.continues:
            script.write_text(_build_continues_script(block, prefix_blocks), encoding="utf-8")
        else:
            script.write_text(block.fence.content + "\n", encoding="utf-8")
        cmd = [sys.executable, str(script)]

        try:
            proc = subprocess.run(
                cmd,
                cwd=tmpdir,
                env=env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return None

    stdout = proc.stdout.replace("\r\n", "\n").replace("\r", "\n")
    stderr = proc.stderr.replace("\r\n", "\n").replace("\r", "\n")
    return proc.returncode, stdout, stderr


def check_code(files: list[Path], root: Path, timeout: float) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    for path in files:
        if not is_chapter_file(path, root):
            continue
        rel = relpath_posix(path, root)
        lines = read_text_normalized(path).split("\n")
        fences, _ = parse_fenced_blocks(lines)
        for fence in fences:
            raw_lang = fence.raw_lang
            if raw_lang != "python" and raw_lang.lower() in PYTHON_FENCE_ALIASES:
                diags.append(
                    Diagnostic(
                        rel,
                        fence.start_line,
                        "code",
                        f"Invalid Python fence language {raw_lang!r}; use 'python' instead",
                    )
                )

        blocks = extract_python_blocks(lines, chapter_lang(path, root))

        prior_runnable: list[PythonBlock] = []
        for block in blocks:
            d = block.directives
            line_no = block.fence.start_line

            if d.errors:
                for err in d.errors:
                    diags.append(Diagnostic(rel, d.raw_line or line_no, "code", err))
                continue

            if block.output_header_error:
                diags.append(Diagnostic(rel, line_no, "code", block.output_header_error))
                continue

            if d.is_skipped:
                continue

            # Validate directive combinations
            has_expected = block.expected_output is not None
            if d.no_output and has_expected:
                diags.append(
                    Diagnostic(rel, line_no, "code", "'no-output' cannot be combined with an Expected output block")
                )
                continue
            if d.no_output and d.expect_error:
                diags.append(
                    Diagnostic(rel, line_no, "code", "'no-output' cannot be combined with 'expect-error'")
                )
                continue
            if d.expect_error and has_expected:
                diags.append(
                    Diagnostic(rel, line_no, "code", "'expect-error' cannot be combined with an Expected output block")
                )
                continue
            if d.tolerance is not None and not has_expected:
                diags.append(
                    Diagnostic(rel, line_no, "code", "'tolerance' requires an Expected output block")
                )
                continue

            if not (has_expected or d.no_output or d.expect_error):
                diags.append(
                    Diagnostic(
                        rel,
                        line_no,
                        "code",
                        "Python block has neither Expected output nor a valid ci marker (no-output, expect-error=..., skip: <reason>)",
                    )
                )
                continue

            if d.continues and not prior_runnable:
                diags.append(
                    Diagnostic(
                        rel,
                        line_no,
                        "code",
                        "'continues' used on a block with no prior runnable Python block in this chapter",
                    )
                )
                continue

            result = _run_python_block(block, prior_runnable if d.continues else [], timeout)
            if result is None:
                diags.append(Diagnostic(rel, line_no, "code", f"Execution timed out after {timeout}s"))
                continue

            returncode, stdout, stderr = result

            if d.expect_error:
                if returncode == 0:
                    diags.append(
                        Diagnostic(
                            rel,
                            line_no,
                            "code",
                            f"Expected exception {d.expect_error}, but block exited with code 0",
                        )
                    )
                elif not _matches_expected_exception(stderr, d.expect_error):
                    last_line = next((ln for ln in reversed(stderr.splitlines()) if ln.strip()), "<empty stderr>")
                    diags.append(
                        Diagnostic(
                            rel,
                            line_no,
                            "code",
                            f"Expected exception {d.expect_error}, got exit code {returncode} ({last_line})",
                        )
                    )
                # expect-error blocks are not added to prior_runnable
                continue

            if returncode != 0:
                last_line = next((ln for ln in reversed(stderr.splitlines()) if ln.strip()), "<no stderr>")
                diags.append(
                    Diagnostic(
                        rel,
                        line_no,
                        "code",
                        f"Python block exited with code {returncode}: {last_line}",
                    )
                )
                continue

            if d.no_output:
                if stdout != "":
                    diags.append(
                        Diagnostic(
                            rel,
                            line_no,
                            "code",
                            f"Block marked 'no-output' produced stdout: {stdout!r}",
                        )
                    )
            else:
                assert block.expected_output is not None
                if d.tolerance is not None:
                    diff = compare_with_tolerance(block.expected_output, stdout, d.tolerance)
                    if diff is not None:
                        diags.append(Diagnostic(rel, line_no, "code", diff))
                else:
                    if stdout != block.expected_output:
                        diags.append(
                            Diagnostic(
                                rel,
                                line_no,
                                "code",
                                f"Output mismatch: expected {block.expected_output!r}, got {stdout!r}",
                            )
                        )

            prior_runnable.append(block)

    return diags


def _tokenize_without_comments(code: str) -> list[tuple[int, str]] | None:
    tokens: list[tuple[int, str]] = []
    ignored = {tokenize.COMMENT, tokenize.NL, tokenize.ENDMARKER, tokenize.ENCODING}
    try:
        for tok in tokenize.generate_tokens(io.StringIO(code).readline):
            if tok.type in ignored:
                continue
            tokens.append((tok.type, tok.string))
    except tokenize.TokenError:
        return None
    return tokens


def check_parity(files: list[Path], root: Path, all_chapters: list[Path]) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    selected_set = {p.resolve() for p in files}

    en_map: dict[str, Path] = {}
    ko_map: dict[str, Path] = {}
    for ch in all_chapters:
        rel = ch.resolve().relative_to(root.resolve())
        sub = Path(*rel.parts[1:]).as_posix()
        if rel.parts[0] == "en":
            en_map[sub] = ch
        elif rel.parts[0] == "ko":
            ko_map[sub] = ch

    all_subs = sorted(set(en_map) | set(ko_map))
    for sub in all_subs:
        en_path = en_map.get(sub)
        ko_path = ko_map.get(sub)

        # If a file filter was used, only check pairs involving at least one selected file
        involved = False
        if en_path is not None and en_path.resolve() in selected_set:
            involved = True
        if ko_path is not None and ko_path.resolve() in selected_set:
            involved = True
        if not involved:
            continue

        if en_path is None:
            assert ko_path is not None
            diags.append(
                Diagnostic(
                    relpath_posix(ko_path, root),
                    1,
                    "parity",
                    f"Missing English mirror chapter: en/{sub}",
                )
            )
            continue
        if ko_path is None:
            diags.append(
                Diagnostic(
                    relpath_posix(en_path, root),
                    1,
                    "parity",
                    f"Missing Korean mirror chapter: ko/{sub}",
                )
            )
            continue

        en_rel = relpath_posix(en_path, root)
        ko_rel = relpath_posix(ko_path, root)
        en_blocks = extract_python_blocks(read_text_normalized(en_path).split("\n"), "en")
        ko_blocks = extract_python_blocks(read_text_normalized(ko_path).split("\n"), "ko")

        if len(en_blocks) != len(ko_blocks):
            diags.append(
                Diagnostic(
                    en_rel,
                    1,
                    "parity",
                    f"Python block count mismatch with {ko_rel}: en has {len(en_blocks)}, ko has {len(ko_blocks)}",
                )
            )
            continue

        for eb, kb in zip(en_blocks, ko_blocks):
            en_markers = eb.directives.normalized_markers()
            ko_markers = kb.directives.normalized_markers()
            if en_markers != ko_markers:
                en_desc = ", ".join(en_markers) if en_markers else "(none)"
                ko_desc = ", ".join(ko_markers) if ko_markers else "(none)"
                diags.append(
                    Diagnostic(
                        en_rel,
                        eb.fence.start_line,
                        "parity",
                        f"Mismatched ci markers for Python block #{eb.index + 1} with {ko_rel}:{kb.fence.start_line}: en has [{en_desc}], ko has [{ko_desc}]",
                    )
                )
                continue

            if eb.directives.localized and kb.directives.localized:
                continue

            en_tokens = _tokenize_without_comments(eb.fence.content)
            ko_tokens = _tokenize_without_comments(kb.fence.content)
            if en_tokens is None or ko_tokens is None:
                if eb.fence.content != kb.fence.content:
                    diags.append(
                        Diagnostic(
                            en_rel,
                            eb.fence.start_line,
                            "parity",
                            f"Python block #{eb.index + 1} differs from {ko_rel}:{kb.fence.start_line} (unable to tokenize)",
                        )
                    )
            elif en_tokens != ko_tokens:
                diags.append(
                    Diagnostic(
                        en_rel,
                        eb.fence.start_line,
                        "parity",
                        f"Python block #{eb.index + 1} code tokens differ from {ko_rel}:{kb.fence.start_line} (only comments may differ unless marked 'localized')",
                    )
                )

            if eb.expected_output != kb.expected_output:
                diags.append(
                    Diagnostic(
                        en_rel,
                        eb.expected_output_line or eb.fence.start_line,
                        "parity",
                        f"Expected output for Python block #{eb.index + 1} differs from {ko_rel}:{kb.expected_output_line or kb.fence.start_line} (mark 'localized' if intentional)",
                    )
                )

    return diags


def _strip_heading_markdown(text: str) -> str:
    # Remove HTML tags
    text = re.sub(r"<[^>]+>", "", text)
    # Images ![alt](url) -> alt
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    # Links [label](url) -> label
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    # Remove inline code backticks (keep content)
    text = text.replace("`", "")
    # Remove emphasis markers (* and ~)
    text = text.replace("*", "").replace("~", "")
    return text.strip()


def github_slugify(heading_text: str) -> str:
    cleaned = _strip_heading_markdown(heading_text).lower()
    out: list[str] = []
    for ch in cleaned:
        if ch == " ":
            out.append("-")
        elif ch in ("-", "_"):
            out.append(ch)
        else:
            cat = unicodedata.category(ch)
            if cat and cat[0] in ("L", "M", "N"):
                out.append(ch)
    return "".join(out)


def extract_anchors(path: Path) -> set[str]:
    lines = read_text_normalized(path).split("\n")
    _, fenced_lines = parse_fenced_blocks(lines)

    anchors: set[str] = set()
    counts: dict[str, int] = {}

    for idx, line in enumerate(lines, start=1):
        if idx in fenced_lines:
            continue
        m = HEADING_RE.match(line)
        if m:
            raw_title = (m.group(2) or "").strip()
            # Strip optional closing ATX hashes
            raw_title = re.sub(r"[ \t]+#+[ \t]*$", "", raw_title)
            base = github_slugify(raw_title)
            if base:
                if base not in counts and base not in anchors:
                    anchors.add(base)
                    counts[base] = 1
                else:
                    n = counts.get(base, 1)
                    while f"{base}-{n}" in anchors:
                        n += 1
                    anchors.add(f"{base}-{n}")
                    counts[base] = n + 1

        masked, _ = scan_inline_code_and_github_math(line)
        for hm in HTML_ID_RE.finditer(masked):
            anchors.add(hm.group(1))
        for hm in GENERAL_HTML_ID_RE.finditer(masked):
            anchors.add(hm.group(1))

    return anchors


def _extract_markdown_link_targets(line: str) -> list[str]:
    """Extract link destinations from a line with inline code already masked."""
    targets: list[str] = []

    # Reference link definition: [label]: url
    ref_m = REF_DEF_RE.match(line)
    if ref_m:
        dest = ref_m.group(2).strip()
        if dest.startswith("<") and dest.endswith(">"):
            dest = dest[1:-1]
        targets.append(dest)
        return targets

    n = len(line)
    i = 0
    while i < n:
        if line[i] == "[" and not is_escaped(line, i):
            # Find matching ]
            depth = 1
            j = i + 1
            while j < n and depth > 0:
                if line[j] == "[" and not is_escaped(line, j):
                    depth += 1
                elif line[j] == "]" and not is_escaped(line, j):
                    depth -= 1
                j += 1
            if depth == 0 and j < n and line[j] == "(":
                # Parse destination with balanced parentheses
                k = j + 1
                while k < n and line[k] in " \t":
                    k += 1
                if k < n and line[k] == "<":
                    end_angle = line.find(">", k + 1)
                    if end_angle != -1:
                        targets.append(line[k + 1 : end_angle].strip())
                        close_paren = line.find(")", end_angle + 1)
                        i = (close_paren + 1) if close_paren != -1 else end_angle + 1
                        continue
                p_depth = 1
                start = k
                while k < n and p_depth > 0:
                    ch = line[k]
                    if ch == "(" and not is_escaped(line, k):
                        p_depth += 1
                    elif ch == ")" and not is_escaped(line, k):
                        p_depth -= 1
                        if p_depth == 0:
                            break
                    k += 1
                if p_depth == 0:
                    raw_dest = line[start:k].strip()
                    # Strip optional title ("..." or '...')
                    dest = raw_dest.split()[0] if raw_dest else ""
                    if dest:
                        targets.append(dest)
                    i = k + 1
                    continue
        i += 1
    return targets


def _exact_case_exists(path: Path) -> bool:
    """Verify path exists with exact case match on case-insensitive filesystems (macOS/Windows)."""
    if not path.exists():
        return False
    resolved = path.resolve()
    parts = path.parts
    # Walk from anchor/root checking directory listings for each component
    cur = Path(resolved.anchor)
    # Build relative parts from the resolved anchor using the un-case-folded path
    # First normalize '..' and '.' lexically without resolving filesystem case
    norm_str = os.path.normpath(str(path))
    norm = Path(norm_str)
    cur = Path(norm.anchor)
    for part in norm.parts[1:]:
        try:
            entries = os.listdir(cur)
        except OSError:
            return False
        if part not in entries:
            return False
        cur = cur / part
    return True


def check_links(files: list[Path], root: Path) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    anchor_cache: dict[Path, set[str]] = {}

    def get_anchors(target: Path) -> set[str]:
        key = target.resolve()
        if key not in anchor_cache:
            anchor_cache[key] = extract_anchors(target)
        return anchor_cache[key]

    for path in files:
        rel = relpath_posix(path, root)
        lines = read_text_normalized(path).split("\n")
        _, fenced_lines = parse_fenced_blocks(lines)

        for idx, line in enumerate(lines, start=1):
            if idx in fenced_lines:
                continue
            masked, _ = scan_inline_code_and_github_math(line)
            for raw_target in _extract_markdown_link_targets(masked):
                if not raw_target or URL_SCHEME_RE.match(raw_target):
                    continue
                if "#" in raw_target:
                    path_part, anchor_part = raw_target.split("#", 1)
                else:
                    path_part, anchor_part = raw_target, ""

                path_part = unquote(path_part)
                anchor_decoded = unquote(anchor_part)

                if path_part == "":
                    target_path = path
                else:
                    if path_part.startswith("/"):
                        target_path = root / path_part.lstrip("/")
                    else:
                        target_path = path.parent / path_part

                    if not _exact_case_exists(target_path):
                        diags.append(
                            Diagnostic(
                                rel,
                                idx,
                                "links",
                                f"Broken relative link target: {raw_target}",
                            )
                        )
                        continue

                if anchor_part:
                    anchor_target = target_path
                    if anchor_target.is_dir():
                        readme = anchor_target / "README.md"
                        if readme.exists():
                            anchor_target = readme
                        else:
                            diags.append(
                                Diagnostic(
                                    rel,
                                    idx,
                                    "links",
                                    f"Anchor points to directory without README.md: {raw_target}",
                                )
                            )
                            continue
                    if anchor_target.suffix.lower() == ".md":
                        anchors = get_anchors(anchor_target)
                        if anchor_decoded not in anchors and anchor_part not in anchors:
                            diags.append(
                                Diagnostic(
                                    rel,
                                    idx,
                                    "links",
                                    f"Broken anchor '#{anchor_part}' in link: {raw_target}",
                                )
                            )

    return diags


def _find_table_lines(lines: list[str], fenced_lines: set[int]) -> set[int]:
    """Identify 1-indexed line numbers that are Markdown table rows."""
    table_lines: set[int] = set()
    n = len(lines)
    idx = 1
    while idx <= n:
        if idx in fenced_lines:
            idx += 1
            continue
        line = lines[idx - 1]
        if TABLE_SEP_RE.match(line) or TABLE_SEP_SINGLE_RE.match(line):
            # Header row is immediately before separator if non-fenced and has '|'
            if idx >= 2 and (idx - 1) not in fenced_lines and "|" in lines[idx - 2]:
                table_lines.add(idx - 1)
            table_lines.add(idx)
            j = idx + 1
            while j <= n and j not in fenced_lines:
                body = lines[j - 1].strip()
                if not body or "|" not in body:
                    break
                table_lines.add(j)
                j += 1
            idx = j
            continue
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|") and stripped.count("|") >= 2:
            table_lines.add(idx)
        idx += 1
    return table_lines


def _extract_inline_math_spans(masked_line: str) -> list[tuple[int, int, str]]:
    """Return list of (start, end, inner_content) for inline $...$ spans on a line.

    Expects inline code spans and $$...$$ display math to already be masked out.
    """
    spans: list[tuple[int, int, str]] = []
    n = len(masked_line)
    i = 0
    while i < n:
        if masked_line[i] != "$" or is_escaped(masked_line, i):
            i += 1
            continue
        if i + 1 < n and masked_line[i + 1] == "$":
            i += 2
            continue
        if i + 1 >= n or masked_line[i + 1].isspace():
            i += 1
            continue

        j = i + 1
        close_pos = -1
        while j < n:
            if masked_line[j] == "$" and not is_escaped(masked_line, j):
                close_pos = j
                break
            j += 1

        if close_pos == -1:
            break

        if (close_pos + 1 < n and masked_line[close_pos + 1] == "$") or masked_line[
            close_pos - 1
        ].isspace():
            i = close_pos
            continue

        spans.append((i, close_pos + 1, masked_line[i + 1 : close_pos]))
        i = close_pos + 1
    return spans


def _check_math_segment(
    rel: str,
    line_no: int,
    math_text: str,
    *,
    allow_eol_double_backslash: bool,
    in_table_cell: bool,
) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    n = len(math_text)
    i = 0
    while i < n:
        ch = math_text[i]
        if ch == "\\" and i + 1 < n:
            nxt = math_text[i + 1]
            if nxt in ASCII_PUNCT:
                seq = math_text[i : i + 2]
                if seq == r"\\" and allow_eol_double_backslash and math_text[i + 2 :].strip() == "":
                    i += 2
                    continue
                diags.append(
                    Diagnostic(
                        rel,
                        line_no,
                        "pages-syntax",
                        (
                            f"Pages-incompatible backslash escape '{seq}' inside math; "
                            r"use \lbrace/\rbrace, \Vert/\lVert/\rVert/\lvert/\rvert/\mid, "
                            r"\quad (or omit), and place \\ only at the end of a display math line"
                        ),
                    )
                )
                i += 2
                continue
        elif ch == "|" and in_table_cell:
            diags.append(
                Diagnostic(
                    rel,
                    line_no,
                    "pages-syntax",
                    r"Pages-incompatible raw '|' inside math in a Markdown table cell; use \mid or \lvert/\rvert instead",
                )
            )
        i += 1
    return diags


def check_pages_syntax(files: list[Path], root: Path) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    for path in files:
        rel = relpath_posix(path, root)
        lines = read_text_normalized(path).split("\n")
        fences, fenced_lines = parse_fenced_blocks(lines)
        table_lines = _find_table_lines(lines, fenced_lines)

        for fence in fences:
            if fence.lang == "math":
                diags.append(
                    Diagnostic(
                        rel,
                        fence.start_line,
                        "pages-syntax",
                        "Pages-incompatible math code fence (```math); use $$ ... $$ instead",
                    )
                )

        in_display_math = False
        details_depth = 0
        for idx, line in enumerate(lines, start=1):
            if idx in fenced_lines:
                continue

            _, bq_stripped = _strip_blockquote_prefix(line)
            if in_display_math:
                # Check if this line closes the multi-line $$ block
                close_m = re.search(r"(?<!\\)\$\$", bq_stripped)
                if close_m:
                    before_close = bq_stripped[: close_m.start()]
                    if before_close.strip():
                        diags.extend(
                            _check_math_segment(
                                rel,
                                idx,
                                before_close,
                                allow_eol_double_backslash=False,
                                in_table_cell=False,
                            )
                        )
                    in_display_math = False
                    # Update details depth if </details> appears after $$
                    after_close = bq_stripped[close_m.end() :]
                    details_depth += len(DETAILS_OPEN_RE.findall(after_close))
                    details_depth = max(0, details_depth - len(DETAILS_CLOSE_RE.findall(after_close)))
                else:
                    diags.extend(
                        _check_math_segment(
                            rel,
                            idx,
                            bq_stripped,
                            allow_eol_double_backslash=True,
                            in_table_cell=False,
                        )
                    )
                continue

            m_alert = ALERT_RE.match(line)
            if m_alert:
                kind = m_alert.group(1).upper()
                diags.append(
                    Diagnostic(
                        rel,
                        idx,
                        "pages-syntax",
                        f"Pages-incompatible GitHub alert (> [!{kind}])",
                    )
                )

            masked, github_math = scan_inline_code_and_github_math(bq_stripped)
            if github_math:
                diags.append(
                    Diagnostic(
                        rel,
                        idx,
                        "pages-syntax",
                        "Pages-incompatible inline math ($`...`$); use $...$ instead",
                    )
                )

            # Track <details> / <details markdown="1"> depth on this line
            opens_on_line = len(DETAILS_OPEN_RE.findall(masked))
            closes_on_line = len(DETAILS_CLOSE_RE.findall(masked))
            line_in_details = details_depth > 0 or opens_on_line > 0

            in_table = idx in table_lines

            # Standalone $$ delimiter opens a multi-line display math block
            if masked.strip() == "$$":
                if line_in_details:
                    diags.append(
                        Diagnostic(
                            rel,
                            idx,
                            "pages-syntax",
                            r"Display math '$$' inside <details> is left raw by GitHub when the page has inline math; use a paragraph with $\displaystyle ...$ instead",
                        )
                    )
                in_display_math = True
                details_depth = max(0, details_depth + opens_on_line - closes_on_line)
                continue

            # Check single-line $$...$$ display math spans and mask them before inline $...$
            single_display_spans: list[tuple[int, int, str]] = []
            for dm in re.finditer(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", masked):
                single_display_spans.append((dm.start(), dm.end(), dm.group(1)))
                if line_in_details:
                    diags.append(
                        Diagnostic(
                            rel,
                            idx,
                            "pages-syntax",
                            r"Display math '$$' inside <details> is left raw by GitHub when the page has inline math; use a paragraph with $\displaystyle ...$ instead",
                        )
                    )
                diags.extend(
                    _check_math_segment(
                        rel,
                        idx,
                        dm.group(1),
                        allow_eol_double_backslash=False,
                        in_table_cell=in_table,
                    )
                )

            # Mask out matched single-line $$...$$
            if single_display_spans:
                chars = list(masked)
                for s_start, s_end, _ in single_display_spans:
                    for k in range(s_start, s_end):
                        chars[k] = " "
                masked_no_display = "".join(chars)
            else:
                masked_no_display = masked

            # Check for unclosed $$ opening multi-line display math with content on the same line
            open_dm = re.search(r"(?<!\\)\$\$", masked_no_display)
            if open_dm:
                if line_in_details:
                    diags.append(
                        Diagnostic(
                            rel,
                            idx,
                            "pages-syntax",
                            r"Display math '$$' inside <details> is left raw by GitHub when the page has inline math; use a paragraph with $\displaystyle ...$ instead",
                        )
                    )
                before_open = masked_no_display[: open_dm.start()]
                after_open = masked_no_display[open_dm.end() :]
                for _, _, inner in _extract_inline_math_spans(before_open):
                    diags.extend(
                        _check_math_segment(
                            rel,
                            idx,
                            inner,
                            allow_eol_double_backslash=False,
                            in_table_cell=in_table,
                        )
                    )
                if after_open.strip():
                    diags.extend(
                        _check_math_segment(
                            rel,
                            idx,
                            after_open,
                            allow_eol_double_backslash=True,
                            in_table_cell=False,
                        )
                    )
                in_display_math = True
                details_depth = max(0, details_depth + opens_on_line - closes_on_line)
                continue

            for _, _, inner in _extract_inline_math_spans(masked_no_display):
                diags.extend(
                    _check_math_segment(
                        rel,
                        idx,
                        inner,
                        allow_eol_double_backslash=False,
                        in_table_cell=in_table,
                    )
                )

            details_depth = max(0, details_depth + opens_on_line - closes_on_line)

    return diags


def _strip_markdown_links_and_urls(line: str) -> str:
    # Remove link destinations ](...) while keeping link text
    line = re.sub(r"\]\([^)]*\)", "]", line)
    line = BARE_URL_RE.sub(" ", line)
    line = HTML_ENTITY_RE.sub(" ", line)
    return line


def check_process_content(files: list[Path], root: Path) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    for path in files:
        if not is_chapter_file(path, root):
            continue
        rel = relpath_posix(path, root)
        lines = read_text_normalized(path).split("\n")
        _, fenced_lines = parse_fenced_blocks(lines)

        for idx, line in enumerate(lines, start=1):
            if idx in fenced_lines:
                continue

            if PROCESS_VERIFICATION_RE.search(line):
                diags.append(
                    Diagnostic(
                        rel,
                        idx,
                        "process-content",
                        "Chapter contains 'Verification Record' process artifact",
                    )
                )

            if PROCESS_STATUS_RE.search(line):
                diags.append(
                    Diagnostic(
                        rel,
                        idx,
                        "process-content",
                        "Chapter contains 'status:' process metadata",
                    )
                )

            masked, _ = scan_inline_code_and_github_math(line)
            prose = _strip_markdown_links_and_urls(masked)

            m_explicit = PROCESS_EXPLICIT_REF_RE.search(prose)
            if m_explicit:
                diags.append(
                    Diagnostic(
                        rel,
                        idx,
                        "process-content",
                        f"Chapter contains issue/PR reference: {m_explicit.group(0)!r}",
                    )
                )
            else:
                m_bare = PROCESS_BARE_ISSUE_RE.search(prose)
                if m_bare:
                    diags.append(
                        Diagnostic(
                            rel,
                            idx,
                            "process-content",
                            f"Chapter contains issue/PR number reference: {m_bare.group(0)!r}",
                        )
                    )

            m_en = PROCESS_EN_PHRASES_RE.search(prose)
            if m_en:
                diags.append(
                    Diagnostic(
                        rel,
                        idx,
                        "process-content",
                        f"Chapter contains process placeholder text: {m_en.group(0)!r}",
                    )
                )

            m_ko = PROCESS_KO_PHRASES_RE.search(prose)
            if m_ko:
                diags.append(
                    Diagnostic(
                        rel,
                        idx,
                        "process-content",
                        f"Chapter contains Korean process placeholder text: {m_ko.group(0)!r}",
                    )
                )

    return diags


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith(r"\|"):
        stripped = stripped[:-1]
    cells: list[str] = []
    cur: list[str] = []
    i = 0
    while i < len(stripped):
        if stripped[i] == "\\" and i + 1 < len(stripped) and stripped[i + 1] == "|":
            cur.append("|")
            i += 2
        elif stripped[i] == "|":
            cells.append("".join(cur).strip())
            cur = []
            i += 1
        else:
            cur.append(stripped[i])
            i += 1
    cells.append("".join(cur).strip())
    return cells


def check_glossary(files: list[Path], root: Path, explicit_filter: bool) -> list[Diagnostic]:
    term_path = root / "standards" / "TERMINOLOGY.md"
    if explicit_filter:
        selected_set = {p.resolve() for p in files}
        if term_path.resolve() not in selected_set:
            return []

    rel = relpath_posix(term_path, root)
    if not term_path.exists():
        return [Diagnostic(rel, 1, "glossary", "Glossary file standards/TERMINOLOGY.md not found")]

    lines = read_text_normalized(term_path).split("\n")
    _, fenced_lines = parse_fenced_blocks(lines)

    in_glossary = False
    table_started = False
    saw_separator = False
    seen_ids: dict[str, int] = {}
    diags: list[Diagnostic] = []

    for idx, line in enumerate(lines, start=1):
        if idx in fenced_lines:
            continue
        m_head = HEADING_RE.match(line)
        if m_head:
            level = len(m_head.group(1))
            title = (m_head.group(2) or "").strip().lower()
            if level == 2 and title == "glossary":
                in_glossary = True
                continue
            elif in_glossary and level <= 2:
                break

        if not in_glossary:
            continue

        stripped = line.strip()
        if not stripped.startswith("|"):
            if table_started and saw_separator:
                break
            continue

        if not table_started:
            cells = _split_table_row(stripped)
            if cells and cells[0].lower() == "id":
                table_started = True
            continue

        if not saw_separator:
            cells = _split_table_row(stripped)
            if cells and all(re.match(r"^:?-{3,}:?$", c) for c in cells if c):
                saw_separator = True
            continue

        cells = _split_table_row(stripped)
        if not cells:
            continue
        gid = cells[0]
        if not gid:
            diags.append(Diagnostic(rel, idx, "glossary", "Empty glossary ID"))
            continue
        if gid in seen_ids:
            first_line = seen_ids[gid]
            diags.append(
                Diagnostic(
                    rel,
                    idx,
                    "glossary",
                    f"Duplicate glossary ID '{gid}' (lines {first_line} and {idx})",
                )
            )
        else:
            seen_ids[gid] = idx

    if not (table_started and saw_separator):
        diags.append(Diagnostic(rel, 1, "glossary", "No glossary table found under '## Glossary'"))

    return diags


def _find_inline_math_quote_violations(masked_line: str) -> list[str]:
    """Find inline $...$ spans directly touching quote marks (ASCII, curly, or CJK)."""
    work = re.sub(r"(?<!\\)\$\$.*?(?<!\\)\$\$", lambda m: " " * len(m.group(0)), masked_line)
    n = len(work)
    hits: list[str] = []
    for start, end, _ in _extract_inline_math_spans(work):
        before = work[start - 1] if start > 0 else ""
        after = work[end] if end < n else ""
        if before in INLINE_MATH_QUOTES or after in INLINE_MATH_QUOTES:
            snippet_start = max(0, start - 1)
            snippet_end = min(n, end + 1)
            hits.append(work[snippet_start:snippet_end])
    return hits


def check_inline_math(files: list[Path], root: Path) -> list[Diagnostic]:
    diags: list[Diagnostic] = []
    for path in files:
        rel = relpath_posix(path, root)
        lines = read_text_normalized(path).split("\n")
        _, fenced_lines = parse_fenced_blocks(lines)

        in_display_math = False
        for idx, line in enumerate(lines, start=1):
            if idx in fenced_lines:
                continue
            _, bq_stripped = _strip_blockquote_prefix(line)
            stripped = bq_stripped.strip()
            if in_display_math:
                if re.search(r"(?<!\\)\$\$", bq_stripped):
                    in_display_math = False
                continue
            if stripped == "$$":
                in_display_math = True
                continue

            masked, _ = scan_inline_code_and_github_math(bq_stripped)
            # Check for unclosed $$ opening multi-line display math
            masked_no_single = re.sub(
                r"(?<!\\)\$\$.*?(?<!\\)\$\$", lambda m: " " * len(m.group(0)), masked
            )
            open_dm = re.search(r"(?<!\\)\$\$", masked_no_single)
            if open_dm:
                in_display_math = True
                masked = masked[: open_dm.start()]

            for snippet in _find_inline_math_quote_violations(masked):
                diags.append(
                    Diagnostic(
                        rel,
                        idx,
                        "inline-math",
                        f"Inline math directly touches quote mark ({snippet!r}); GitHub will not render it as math",
                    )
                )

    return diags


def collect_chapter_imports(chapters: list[Path], root: Path) -> list[str]:
    stdlib = set(sys.stdlib_module_names) | {"__future__", "builtins"}
    packages: set[str] = set()

    for path in chapters:
        lines = read_text_normalized(path).split("\n")
        blocks = extract_python_blocks(lines, chapter_lang(path, root))
        for block in blocks:
            if block.directives.is_skipped:
                continue
            try:
                tree = ast.parse(block.fence.content)
            except SyntaxError:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        top = alias.name.split(".")[0]
                        if top and top not in stdlib:
                            packages.add(IMPORT_TO_PACKAGE.get(top, top))
                elif isinstance(node, ast.ImportFrom):
                    if node.level == 0 and node.module:
                        top = node.module.split(".")[0]
                        if top and top not in stdlib:
                            packages.add(IMPORT_TO_PACKAGE.get(top, top))

    return sorted(packages)


def run_smoke_test(root: Path, timeout: float) -> int:
    repro_path = root / "standards" / "REPRODUCIBILITY.md"
    rel = relpath_posix(repro_path, root)
    if not repro_path.exists():
        print(f"{rel}:1: [smoke-test] standards/REPRODUCIBILITY.md not found", file=sys.stderr)
        return 1

    lines = read_text_normalized(repro_path).split("\n")
    fences, fenced_lines = parse_fenced_blocks(lines)

    # Locate the Smoke test heading
    smoke_heading_line: int | None = None
    next_heading_line: int | None = None
    for idx, line in enumerate(lines, start=1):
        if idx in fenced_lines:
            continue
        m = HEADING_RE.match(line)
        if not m:
            continue
        title = (m.group(2) or "").strip().lower()
        if smoke_heading_line is None:
            if "smoke test" in title:
                smoke_heading_line = idx
        else:
            next_heading_line = idx
            break

    smoke_block: FencedBlock | None = None
    if smoke_heading_line is not None:
        for fence in fences:
            if fence.blockquote_depth != 0 or fence.lang != "python":
                continue
            if fence.start_line > smoke_heading_line and (
                next_heading_line is None or fence.start_line < next_heading_line
            ):
                smoke_block = fence
                break

    if smoke_block is None:
        print(f"{rel}:1: [smoke-test] Could not find smoke_test.py Python block", file=sys.stderr)
        return 1

    env = os.environ.copy()
    env.pop("PYTHONUTF8", None)
    env["PYTHONIOENCODING"] = "utf-8"
    with tempfile.TemporaryDirectory(prefix="frilai_smoke_") as tmpdir:
        script = Path(tmpdir) / "smoke_test.py"
        script.write_text(smoke_block.content + "\n", encoding="utf-8")
        try:
            proc = subprocess.run(
                [sys.executable, str(script)],
                cwd=tmpdir,
                env=env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            print(
                f"{rel}:{smoke_block.start_line}: [smoke-test] Timed out after {timeout}s",
                file=sys.stderr,
            )
            return 1

    stdout = proc.stdout.replace("\r\n", "\n").replace("\r", "\n")
    stderr = proc.stderr.replace("\r\n", "\n").replace("\r", "\n")
    if stdout:
        print(stdout, end="")

    if proc.returncode != 0:
        if stderr:
            print(stderr, end="", file=sys.stderr)
        print(
            f"{rel}:{smoke_block.start_line}: [smoke-test] Exited with code {proc.returncode}",
            file=sys.stderr,
        )
        return 1

    if not any(ln.strip() == "smoke test passed" for ln in stdout.splitlines()):
        print(
            f"{rel}:{smoke_block.start_line}: [smoke-test] Expected 'smoke test passed' in stdout",
            file=sys.stderr,
        )
        return 1

    return 0


def run_checks(
    root: Path,
    selected_checks: Iterable[str],
    target_files: list[Path] | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> list[Diagnostic]:
    all_md = discover_markdown_files(root)
    all_chapters = [p for p in all_md if is_chapter_file(p, root)]
    explicit_filter = target_files is not None
    files = target_files if target_files is not None else all_md

    diags: list[Diagnostic] = []
    checks = list(selected_checks)

    if "code" in checks:
        diags.extend(check_code(files, root, timeout))
    if "parity" in checks:
        diags.extend(check_parity(files, root, all_chapters))
    if "links" in checks:
        diags.extend(check_links(files, root))
    if "pages-syntax" in checks:
        diags.extend(check_pages_syntax(files, root))
    if "process-content" in checks:
        diags.extend(check_process_content(files, root))
    if "glossary" in checks:
        diags.extend(check_glossary(files, root, explicit_filter))
    if "inline-math" in checks:
        diags.extend(check_inline_math(files, root))

    diags.sort(key=lambda d: (d.relpath, d.line, d.check, d.message))
    return diags


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Verify FrilAI book chapters, links, syntax, glossary, and runnable code."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Optional file or directory paths to check (default: entire repository).",
    )
    parser.add_argument(
        "--file",
        dest="extra_files",
        action="append",
        default=[],
        help="Specific file path to check (repeatable).",
    )
    parser.add_argument(
        "--check",
        dest="checks",
        action="append",
        choices=ALL_CHECKS,
        help="Run a specific check (repeatable).",
    )
    parser.add_argument(
        "--list-checks",
        action="store_true",
        help="List all available checks and exit.",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--static-only",
        action="store_true",
        help="Run static checks only (checks 2-7: parity, links, pages-syntax, process-content, glossary, inline-math).",
    )
    mode.add_argument(
        "--code-only",
        action="store_true",
        help="Run code execution check only (check 1: code).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help="Per-block execution timeout in seconds (default: 300).",
    )
    parser.add_argument(
        "--list-imports",
        action="store_true",
        help="Print sorted non-stdlib top-level packages imported by runnable chapter blocks.",
    )
    parser.add_argument(
        "--smoke-test",
        action="store_true",
        help="Extract and run smoke_test.py from standards/REPRODUCIBILITY.md.",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Repository root directory (default: parent of tools/).",
    )
    return parser


def _resolve_target_files(raw_paths: list[str], root: Path) -> list[Path]:
    resolved: list[Path] = []
    seen: set[Path] = set()
    for raw in raw_paths:
        p = Path(raw)
        if not p.is_absolute():
            candidate = (Path.cwd() / p).resolve()
            if not candidate.exists():
                candidate = (root / p).resolve()
            p = candidate
        else:
            p = p.resolve()
        if not p.exists():
            raise FileNotFoundError(f"Path not found: {raw}")
        if p.is_dir():
            for md in discover_markdown_files(p):
                rp = md.resolve()
                if rp not in seen:
                    seen.add(rp)
                    resolved.append(rp)
        else:
            if p not in seen:
                seen.add(p)
                resolved.append(p)
    return resolved


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_checks:
        for name in ALL_CHECKS:
            print(f"{name:16s} {CHECK_DESCRIPTIONS[name]}")
        return 0

    if args.timeout <= 0:
        parser.error("--timeout must be positive")

    root = (args.root or Path(__file__).resolve().parent.parent).resolve()

    if args.smoke_test:
        return run_smoke_test(root, args.timeout)

    raw_paths = list(args.paths) + list(args.extra_files)
    target_files: list[Path] | None = None
    if raw_paths:
        try:
            target_files = _resolve_target_files(raw_paths, root)
        except FileNotFoundError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2

    if args.list_imports:
        chapters = (
            [p for p in target_files if is_chapter_file(p, root)]
            if target_files is not None
            else discover_chapter_files(root)
        )
        for pkg in collect_chapter_imports(chapters, root):
            print(pkg)
        return 0

    if args.checks:
        selected_checks = list(dict.fromkeys(args.checks))
    elif args.static_only:
        selected_checks = list(STATIC_CHECKS)
    elif args.code_only:
        selected_checks = ["code"]
    else:
        selected_checks = list(ALL_CHECKS)

    diags = run_checks(root, selected_checks, target_files=target_files, timeout=args.timeout)
    for d in diags:
        print(d.format())

    if diags:
        checks_with_errors = len({d.check for d in diags})
        print(
            f"FAILED: {len(diags)} issue(s) found across {checks_with_errors} check(s).",
            file=sys.stderr,
        )
        return 1

    print(f"OK: {len(selected_checks)} check(s) passed.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
