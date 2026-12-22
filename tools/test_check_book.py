"""Self-contained unit tests for tools/check_book.py (stdlib unittest only)."""

from __future__ import annotations

import io
import os
import sys
import tempfile
import textwrap
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import check_book  # noqa: E402


class BookFixtureMixin:
    def make_repo(self) -> tempfile.TemporaryDirectory[str]:
        return tempfile.TemporaryDirectory(prefix="frilai_test_")

    def write(self, root: Path, rel: str, content: str) -> Path:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")
        return path

    def run_check(self, root: Path, check_name: str, timeout: float = 30.0) -> list[check_book.Diagnostic]:
        return check_book.run_checks(root, [check_name], timeout=timeout)


class TestCheck1Code(BookFixtureMixin, unittest.TestCase):
    def test_expected_output_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-basic.md",
                """
                # Basic

                ```python
                print("hello", 1 + 2)
                ```

                **Expected output**

                ```text
                hello 3
                ```
                """,
            )
            self.write(
                root,
                "ko/00-test/01-basic.md",
                """
                # 기본

                ```python
                # 한국어 주석
                print("hello", 1 + 2)
                ```

                **예상 출력**

                ```text
                hello 3
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

            # Mismatch must fail
            self.write(
                root,
                "en/00-test/01-basic.md",
                """
                # Basic

                ```python
                print("hello", 1 + 2)
                ```

                **Expected output**

                ```text
                hello 999
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertEqual(diags[0].check, "code")
            self.assertIn("Output mismatch", diags[0].message)

    def test_unmarked_without_expected_output_fails_and_passes_when_marked(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-unmarked.md",
                """
                # Unmarked

                ```python
                x = 1 + 1
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("neither Expected output nor a valid ci marker", diags[0].message)

            # Adding no-output makes it pass
            self.write(
                root,
                "en/00-test/01-unmarked.md",
                """
                # Marked

                <!-- ci: no-output -->
                ```python
                x = 1 + 1
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

    def test_no_output_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-noout.md",
                """
                # No output

                <!-- ci: no-output -->
                ```python
                assert 2 + 2 == 4
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

            # Printing anything must fail
            self.write(
                root,
                "en/00-test/01-noout.md",
                """
                # No output fails

                <!-- ci: no-output -->
                ```python
                print("unexpected")
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("no-output", diags[0].message)

    def test_continues_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-cont.md",
                """
                # Continues

                ```python
                base = 10
                print("first", base)
                ```

                **Expected output**

                ```text
                first 10
                ```

                <!-- ci: continues -->
                ```python
                doubled = base * 2
                print("second", doubled)
                ```

                **Expected output**

                ```text
                second 20
                ```

                <!-- ci: continues; no-output -->
                ```python
                assert doubled == 20
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

            # Failing case 1: continues output includes earlier block's output (should only be what this block adds)
            self.write(
                root,
                "en/00-test/01-cont.md",
                """
                # Continues mismatch

                ```python
                base = 10
                print("first", base)
                ```

                **Expected output**

                ```text
                first 10
                ```

                <!-- ci: continues -->
                ```python
                print("second", base * 2)
                ```

                **Expected output**

                ```text
                first 10
                second 20
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("Output mismatch", diags[0].message)

            # Failing case 2: continues alone without Expected output / no-output / expect-error
            self.write(
                root,
                "en/00-test/01-cont.md",
                """
                # Continues alone

                <!-- ci: no-output -->
                ```python
                base = 10
                ```

                <!-- ci: continues -->
                ```python
                x = base + 1
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("neither Expected output nor a valid ci marker", diags[0].message)

    def test_tolerance_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-tol.md",
                """
                # Tolerance

                <!-- ci: tolerance=1e-4 -->
                ```python
                print(f"loss={1/3:.6f} delta={-1e-6:.7f}")
                ```

                **Expected output**

                ```text
                loss=0.333300 delta=0.0000000
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

            # Outside numeric tolerance must fail
            self.write(
                root,
                "en/00-test/01-tol.md",
                """
                # Tolerance exceeded

                <!-- ci: tolerance=1e-6 -->
                ```python
                print("loss=0.334")
                ```

                **Expected output**

                ```text
                loss=0.333
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("numeric mismatch", diags[0].message)

            # Exact non-number text difference must still fail even with tolerance
            self.write(
                root,
                "en/00-test/01-tol.md",
                """
                # Text differs

                <!-- ci: tolerance=1e-2 -->
                ```python
                print("cost=0.333")
                ```

                **Expected output**

                ```text
                loss=0.333
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("text mismatch", diags[0].message)

    def test_expect_error_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-err.md",
                """
                # Expect error

                <!-- ci: expect-error=ValueError -->
                ```python
                int("not-a-number")
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

            # Wrong exception type must fail
            self.write(
                root,
                "en/00-test/01-err.md",
                """
                # Wrong error

                <!-- ci: expect-error=ValueError -->
                ```python
                1 / 0
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("Expected exception ValueError", diags[0].message)

            # Exiting 0 must fail
            self.write(
                root,
                "en/00-test/01-err.md",
                """
                # No error raised

                <!-- ci: expect-error=ValueError -->
                ```python
                x = 1
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("exited with code 0", diags[0].message)

    def test_skip_with_and_without_reason(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-skip.md",
                """
                # Skip with reason

                <!-- ci: skip: machine-dependent timing output -->
                ```python
                raise RuntimeError("must not be executed")
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

            # skip with empty reason must fail
            self.write(
                root,
                "en/00-test/01-skip.md",
                """
                # Skip empty reason

                <!-- ci: skip:   -->
                ```python
                print("nope")
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("requires a non-empty reason", diags[0].message)

            # bare skip without colon must also fail
            self.write(
                root,
                "en/00-test/01-skip.md",
                """
                # Bare skip

                <!-- ci: skip -->
                ```python
                print("nope")
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("requires a non-empty reason", diags[0].message)

    def test_unknown_directive_fails(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-unknown.md",
                """
                # Unknown directive

                <!-- ci: magic-flag -->
                ```python
                print("hi")
                ```

                **Expected output**

                ```text
                hi
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertIn("Unknown ci directive", diags[0].message)

    def test_real_py_file_supports_process_pool_executor(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-mp.md",
                """
                # Multiprocessing from real .py file

                ```python
                from concurrent.futures import ProcessPoolExecutor


                def square(x):
                    return x * x


                if __name__ == "__main__":
                    with ProcessPoolExecutor(max_workers=2) as pool:
                        print(list(pool.map(square, [1, 2, 3])))
                ```

                **Expected output**

                ```text
                [1, 4, 9]
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

    def test_fence_language_variants_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            # Passing: exact lowercase `python`, plus non-Python fences (and ```py inside a markdown example fence)
            self.write(
                root,
                "en/00-test/01-fence.md",
                """
                # Valid fences

                ```python
                print("ok")
                ```

                **Expected output**

                ```text
                ok
                ```

                ```bash
                echo "not python"
                ```

                ````markdown
                ```py
                print("example inside outer markdown fence")
                ```
                ````
                """,
            )
            self.assertEqual(self.run_check(root, "code"), [])

            # Failing: py, python3, and non-lowercase variants of python / py / python3
            self.write(
                root,
                "en/00-test/01-fence.md",
                """
                # Bad fence languages

                ```py
                print(1)
                ```

                ```python3
                print(2)
                ```

                ```Python
                print(3)
                ```

                ```PY
                print(4)
                ```

                ```PYTHON3
                print(5)
                ```

                ```PYTHON
                print(6)
                ```
                """,
            )
            diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 6)
            for d, variant in zip(diags, ["py", "python3", "Python", "PY", "PYTHON3", "PYTHON"]):
                self.assertEqual(d.check, "code")
                self.assertIn(repr(variant), d.message)
                self.assertIn("use 'python'", d.message)

    def test_pythonioencoding_not_pythonutf8_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            # Passing: PYTHONIOENCODING=utf-8 is set, PYTHONUTF8 is not injected (even if set in parent env),
            # Korean stdout prints cleanly, and explicit encoding="utf-8" file I/O works.
            self.write(
                root,
                "en/00-test/01-enc.md",
                """
                # Encoding environment

                ```python
                import os
                from pathlib import Path

                p = Path("sample.txt")
                p.write_text("한글 테스트", encoding="utf-8")
                print(os.environ.get("PYTHONUTF8"), os.environ.get("PYTHONIOENCODING"), p.read_text(encoding="utf-8"))
                ```

                **Expected output**

                ```text
                None utf-8 한글 테스트
                ```
                """,
            )
            with mock.patch.dict(os.environ, {"PYTHONUTF8": "1"}):
                self.assertEqual(self.run_check(root, "code"), [])

            # Failing: block assuming PYTHONUTF8=1 is set must fail
            self.write(
                root,
                "en/00-test/01-enc.md",
                """
                # Expects PYTHONUTF8=1

                <!-- ci: no-output -->
                ```python
                import os

                assert os.environ.get("PYTHONUTF8") == "1"
                ```
                """,
            )
            with mock.patch.dict(os.environ, {"PYTHONUTF8": "1"}):
                diags = self.run_check(root, "code")
            self.assertEqual(len(diags), 1)
            self.assertEqual(diags[0].check, "code")
            self.assertIn("AssertionError", diags[0].message)

    def test_default_timeout_300_and_timeout_enforcement(self) -> None:
        # Passing: default timeout is 300s (5 minutes) and a fast block passes
        self.assertEqual(check_book.DEFAULT_TIMEOUT, 300.0)
        self.assertEqual(check_book.build_parser().parse_args([]).timeout, 300.0)

        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-fast.md",
                """
                # Fast block

                <!-- ci: no-output -->
                ```python
                x = sum(range(100))
                ```
                """,
            )
            self.assertEqual(check_book.run_checks(root, ["code"]), [])

            # Failing: slow block exceeds configured timeout
            self.write(
                root,
                "en/00-test/01-fast.md",
                """
                # Slow block

                <!-- ci: no-output -->
                ```python
                import time

                time.sleep(2.0)
                ```
                """,
            )
            diags = self.run_check(root, "code", timeout=0.2)
            self.assertEqual(len(diags), 1)
            self.assertEqual(diags[0].check, "code")
            self.assertIn("Execution timed out after 0.2s", diags[0].message)


class TestCheck2Parity(BookFixtureMixin, unittest.TestCase):
    def test_parity_pass_comments_only_and_localized(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-par.md",
                """
                # Parity

                ```python
                # English comment
                print(1 + 1)
                ```

                **Expected output**

                ```text
                2
                ```

                <!-- ci: localized -->
                ```python
                text = "hello"
                print(len(text))
                ```

                **Expected output**

                ```text
                5
                ```
                """,
            )
            self.write(
                root,
                "ko/00-test/01-par.md",
                """
                # 대등성

                ```python
                # 한국어 주석
                # 추가 주석 줄
                print(1 + 1)
                ```

                **예상 출력**

                ```text
                2
                ```

                <!-- ci: localized -->
                ```python
                text = "안녕하세요"
                print(len(text))
                ```

                **예상 출력**

                ```text
                5
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "parity"), [])

    def test_parity_fails_missing_mirror_diff_code_diff_output_and_unilateral_localized(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            # Missing ko mirror
            self.write(root, "en/00-test/01-only-en.md", "# Only EN\n")
            diags = self.run_check(root, "parity")
            self.assertEqual(len(diags), 1)
            self.assertIn("Missing Korean mirror", diags[0].message)

            # Code differs without localized
            self.write(
                root,
                "en/00-test/01-only-en.md",
                """
                # Diff code

                ```python
                print(1 + 1)
                ```

                **Expected output**

                ```text
                2
                ```
                """,
            )
            self.write(
                root,
                "ko/00-test/01-only-en.md",
                """
                # 다른 코드

                ```python
                print(1 + 2)
                ```

                **예상 출력**

                ```text
                2
                ```
                """,
            )
            diags = self.run_check(root, "parity")
            self.assertEqual(len(diags), 1)
            self.assertIn("code tokens differ", diags[0].message)

            # Same code, different expected output without localized
            self.write(
                root,
                "ko/00-test/01-only-en.md",
                """
                # 다른 출력

                ```python
                print(1 + 1)
                ```

                **예상 출력**

                ```text
                3
                ```
                """,
            )
            diags = self.run_check(root, "parity")
            self.assertEqual(len(diags), 1)
            self.assertIn("Expected output", diags[0].message)

            # Unilateral localized marker fails
            self.write(
                root,
                "en/00-test/01-only-en.md",
                """
                # Unilateral

                <!-- ci: localized -->
                ```python
                print("en")
                ```

                **Expected output**

                ```text
                en
                ```
                """,
            )
            diags = self.run_check(root, "parity")
            self.assertEqual(len(diags), 1)
            self.assertIn("Mismatched ci markers", diags[0].message)
            self.assertIn("localized", diags[0].message)

    def test_parity_ci_markers_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            # Passing: matching normalized marker sets (order-independent, localized skip reasons, equivalent float tolerance)
            self.write(
                root,
                "en/00-test/01-markers.md",
                """
                # Markers pass

                <!-- ci: no-output -->
                ```python
                base = 10
                ```

                <!-- ci: continues; no-output -->
                ```python
                assert base == 10
                ```

                <!-- ci: tolerance=1e-4 -->
                ```python
                print(0.1234)
                ```

                **Expected output**

                ```text
                0.1234
                ```

                <!-- ci: skip: machine-dependent timing -->
                ```python
                print("timing")
                ```
                """,
            )
            self.write(
                root,
                "ko/00-test/01-markers.md",
                """
                # 마커 일치

                <!-- ci: no-output -->
                ```python
                base = 10
                ```

                <!-- ci: no-output; continues -->
                ```python
                assert base == 10
                ```

                <!-- ci: tolerance=0.0001 -->
                ```python
                print(0.1234)
                ```

                **예상 출력**

                ```text
                0.1234
                ```

                <!-- ci: skip: 실행 환경마다 다른 시간 -->
                ```python
                print("timing")
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "parity"), [])

            # Failing case 1: continues in en vs skip in ko
            self.write(
                root,
                "en/00-test/01-markers.md",
                """
                # Mismatched continues vs skip

                <!-- ci: no-output -->
                ```python
                base = 10
                ```

                <!-- ci: continues -->
                ```python
                print(base)
                ```

                **Expected output**

                ```text
                10
                ```
                """,
            )
            self.write(
                root,
                "ko/00-test/01-markers.md",
                """
                # 불일치

                <!-- ci: no-output -->
                ```python
                base = 10
                ```

                <!-- ci: skip: reason -->
                ```python
                print(base)
                ```

                **예상 출력**

                ```text
                10
                ```
                """,
            )
            diags = self.run_check(root, "parity")
            self.assertEqual(len(diags), 1)
            self.assertEqual(diags[0].check, "parity")
            self.assertIn("Mismatched ci markers", diags[0].message)
            self.assertIn("continues", diags[0].message)
            self.assertIn("skip", diags[0].message)

            # Failing case 2: tolerance mismatch & localized + extra marker mismatch
            self.write(
                root,
                "en/00-test/01-markers.md",
                """
                # Tolerance and extra marker mismatch

                <!-- ci: tolerance=1e-4 -->
                ```python
                print(0.5)
                ```

                **Expected output**

                ```text
                0.5
                ```

                <!-- ci: localized; no-output -->
                ```python
                text = "hello"
                ```
                """,
            )
            self.write(
                root,
                "ko/00-test/01-markers.md",
                """
                # 허용 오차 및 마커 불일치

                <!-- ci: tolerance=1e-2 -->
                ```python
                print(0.5)
                ```

                **예상 출력**

                ```text
                0.5
                ```

                <!-- ci: localized -->
                ```python
                text = "안녕"
                ```
                """,
            )
            diags = self.run_check(root, "parity")
            self.assertEqual(len(diags), 2)
            self.assertTrue(all("Mismatched ci markers" in d.message for d in diags))


class TestCheck3Links(BookFixtureMixin, unittest.TestCase):
    def test_links_pass_unicode_duplicates_and_code_fence_ignored(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "target.md",
                """
                # 개요 (2026-12-22)

                ## 반복 제목

                ## 반복 제목

                ## 반복 제목
                """,
            )
            self.write(
                root,
                "index.md",
                """
                # Index

                - [Korean heading](target.md#개요-2026-12-22)
                - [First](target.md#반복-제목)
                - [Second](target.md#반복-제목-1)
                - [Third](target.md#반복-제목-2)
                - [External](https://example.com/does-not-exist)

                ```markdown
                [Broken inside fence](missing.md#nope)
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "links"), [])

    def test_links_fail_missing_file_and_missing_anchor(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(root, "target.md", "# Real Heading\n")
            self.write(
                root,
                "index.md",
                """
                # Index

                - [Missing file](does-not-exist.md)
                - [Bad anchor](target.md#wrong-heading)
                """,
            )
            diags = self.run_check(root, "links")
            self.assertEqual(len(diags), 2)
            self.assertIn("Broken relative link", diags[0].message)
            self.assertIn("Broken anchor", diags[1].message)


class TestCheck4PagesSyntax(BookFixtureMixin, unittest.TestCase):
    def test_pages_syntax_clean_examples_and_exclusions_pass(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-clean.md",
                r"""
                # Clean Pages-compatible math and details

                Inline math $x + y = z$, set $\lbrace a, b \rbrace$, norm $\lVert x \rVert_2$,
                spacing $a \quad b$, and conditional $P(A \mid B)$ all pass.

                | Formula | Meaning |
                |---|---|
                | $P(A \mid B)$ | conditional probability |
                | $\lvert x \rvert$ | absolute value |

                $$
                \begin{aligned}
                a &= 1 \\
                b &= 2 \\   
                c &= 3
                \end{aligned}
                $$

                <details>
                <summary>Solution 1</summary>

                $\displaystyle \sum_{i=1}^{n} x_i$

                </details>

                <details markdown="1">
                <summary>Solution 2</summary>

                $\displaystyle \mathrm{MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$

                </details>

                Inline code mentions are ignored: `> [!NOTE]`, ``$`x`$``, `\{a\}`, `$P(A | B)$`, `$$`.

                ````markdown
                > [!WARNING]
                > Example inside 4-backtick fence

                ```math
                x = 1
                ```

                $`y^{(i)}`$
                $a \, b$

                <details>
                $$
                x = 1
                $$
                </details>
                ````
                """,
            )
            self.assertEqual(self.run_check(root, "pages-syntax"), [])

    def test_pages_syntax_flags_math_fence_github_inline_and_alerts(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-bad.md",
                """
                # Bad

                > [!NOTE]
                > Alert text

                Inline $`y^{(i)}`$ math.

                ```math
                x = 1
                ```
                """,
            )
            diags = self.run_check(root, "pages-syntax")
            self.assertEqual(len(diags), 3)
            messages = "\n".join(d.message for d in diags)
            self.assertIn("[!NOTE]", messages)
            self.assertIn("$`...`$", messages)
            self.assertIn("```math", messages)

    def test_pages_syntax_flags_backslash_punctuation_in_math(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-bs.md",
                r"""
                # Backslash punctuation in math

                Set $\{a\}$ fails.
                Thin space $x \, dx$ fails.
                Medium space $x \; y$ fails.
                Norm $\|x\|$ fails.
                Inline double backslash $a \\ b$ fails.

                $$
                a & b \\ c & d
                $$
                """,
            )
            diags = self.run_check(root, "pages-syntax")
            # \{ and \} (2), \, (1), \; (1), \| and \| (2), inline \\ (1), mid-line \\ in display (1) = 8
            self.assertEqual(len(diags), 8)
            lines_flagged = {d.line for d in diags}
            self.assertEqual(lines_flagged, {3, 4, 5, 6, 7, 10})

    def test_pages_syntax_flags_raw_pipe_in_table_cell_math_only(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-table.md",
                r"""
                # Table pipe math

                Outside a table, $|x|$ and $P(A | B)$ are fine.

                | Case | Formula |
                |---|---|
                | Bad | $P(A | B)$ |
                | Good | $P(A \mid B)$ |
                """,
            )
            diags = self.run_check(root, "pages-syntax")
            self.assertEqual(len(diags), 1)
            self.assertEqual(diags[0].line, 7)
            self.assertIn("raw '|'", diags[0].message)
            self.assertIn(r"\mid", diags[0].message)

    def test_pages_syntax_flags_display_math_inside_details(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-details.md",
                """
                # Details display math

                <details>
                <summary>Solution 1</summary>

                $$
                x = 1
                $$

                </details>

                <details markdown="1">
                <summary>Solution 2</summary>

                $$y = 2$$

                </details>
                """,
            )
            diags = self.run_check(root, "pages-syntax")
            self.assertEqual(len(diags), 2)
            self.assertEqual([d.line for d in diags], [6, 15])
            for d in diags:
                self.assertIn(r"\displaystyle", d.message)


class TestCheck5ProcessContent(BookFixtureMixin, unittest.TestCase):
    def test_process_content_pass_clean_chapter_and_non_chapter(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            # Non-chapter files (e.g. standards) are excluded from process-content
            self.write(
                root,
                "standards/REPRODUCIBILITY.md",
                """
                # Reproducibility
                > **Verification Record** · `status: verified`
                PR #12 not written yet
                """,
            )
            # Clean chapter with hex color in code, HTML entity, and link anchor
            self.write(
                root,
                "en/00-test/01-clean.md",
                """
                # Clean chapter

                Color `#123456` in code and entity &#169; and [anchor](01-clean.md#clean-chapter) are fine.

                ```python
                # Verification Record status: PR #12 not written yet
                print(1)
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "process-content"), [])

    def test_process_content_fails_on_all_artifacts(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-proc.md",
                """
                # Process artifacts

                > **Verification Record** · `status: verified`

                See PR #42 and issue #7 and Refs #99 and bare #12.
                This chapter is not written yet.
                Code is not yet verified and not yet measured.
                """,
            )
            self.write(
                root,
                "ko/00-test/01-proc.md",
                """
                # 프로세스 잔여물

                이 장은 아직 작성되지 않았습니다.
                다음 절은 작성 예정입니다.
                코드는 아직 검증하지 않았으며 아직 측정하지 않음.
                """,
            )
            diags = self.run_check(root, "process-content")
            en_msgs = [d.message for d in diags if d.relpath.startswith("en/")]
            ko_msgs = [d.message for d in diags if d.relpath.startswith("ko/")]
            self.assertTrue(any("Verification Record" in m for m in en_msgs))
            self.assertTrue(any("status:" in m for m in en_msgs))
            self.assertTrue(any("PR #42" in m for m in en_msgs))
            self.assertTrue(any("not written yet" in m for m in en_msgs))
            self.assertTrue(any("not yet verified" in m for m in en_msgs))
            self.assertEqual(len(ko_msgs), 3)


class TestCheck6Glossary(BookFixtureMixin, unittest.TestCase):
    def test_glossary_pass_unique_ids(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "standards/TERMINOLOGY.md",
                """
                # Terminology

                ## Glossary

                | ID | English | 한국어 |
                |---|---|---|
                | model | model | 모델 |
                | training | training | 학습 |
                """,
            )
            self.assertEqual(self.run_check(root, "glossary"), [])

    def test_glossary_fail_duplicate_and_empty_ids(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "standards/TERMINOLOGY.md",
                """
                # Terminology

                ## Glossary

                | ID | English | 한국어 |
                |---|---|---|
                | model | model | 모델 |
                | | missing | 누락 |
                | model | model again | 모델 |
                """,
            )
            diags = self.run_check(root, "glossary")
            self.assertEqual(len(diags), 2)
            self.assertIn("Empty glossary ID", diags[0].message)
            self.assertIn("Duplicate glossary ID 'model'", diags[1].message)
            self.assertIn("lines 7 and 9", diags[1].message)


class TestCheck7InlineMath(BookFixtureMixin, unittest.TestCase):
    def test_inline_math_pass_normal_and_currency_and_code(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-math.md",
                """
                # Inline math pass

                Write $w$에 or ($x$) or $\\hat{y}$ ("y hat").
                Prices like "$5 and $10" are currency, not math.
                Inline code `"$w$에"` is ignored.

                ```markdown
                "$w$에" inside code fence is ignored.
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "inline-math"), [])

    def test_inline_math_fail_touching_quotes(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "ko/00-test/01-math.md",
                """
                # Inline math fail

                Double quote before: "$w$에
                Double quote after: $x$"이다
                Single quote before: '$y$'
                Single quote after: $z$'s value
                """,
            )
            diags = self.run_check(root, "inline-math")
            self.assertEqual(len(diags), 4)
            self.assertEqual([d.line for d in diags], [3, 4, 5, 6])

    def test_inline_math_curly_and_cjk_quotes_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            # Passing: spaces separate curly/CJK quotes from inline math, or inside inline code / code fence
            self.write(
                root,
                "ko/00-test/01-quotes.md",
                """
                # Quotes separated from math pass

                Spaced curly double: \u201c $w$ \u201d
                Spaced curly single: \u2018 $x$ \u2019
                Spaced CJK corner: \u300c $y$ \u300d
                Inside inline code: `\u201c$w$\u201d`, `\u300c$y$\u300d`

                ```markdown
                \u201c$w$\u201d \u2018$x$\u2019 \u300c$y$\u300d
                ```
                """,
            )
            self.assertEqual(self.run_check(root, "inline-math"), [])

            # Failing: all 6 curly & CJK quote marks directly touching $...$
            self.write(
                root,
                "ko/00-test/01-quotes.md",
                """
                # Curly and CJK quotes fail

                Left curly double: \u201c$a$
                Right curly double: $b$\u201d
                Left curly single: \u2018$c$
                Right curly single: $d$\u2019
                Left CJK corner: \u300c$e$
                Right CJK corner: $f$\u300d
                """,
            )
            diags = self.run_check(root, "inline-math")
            self.assertEqual(len(diags), 6)
            self.assertEqual([d.line for d in diags], [3, 4, 5, 6, 7, 8])


class TestCliHelpers(BookFixtureMixin, unittest.TestCase):
    def test_list_imports_maps_and_skips_stdlib_and_skipped_blocks(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "en/00-test/01-imp.md",
                """
                # Imports

                <!-- ci: no-output -->
                ```python
                import math
                import numpy as np
                from sklearn.metrics import accuracy_score
                import torch
                ```

                <!-- ci: skip: optional heavy demo -->
                ```python
                import skipped_pkg
                ```
                """,
            )
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = check_book.main(["--root", str(root), "--list-imports"])
            self.assertEqual(rc, 0)
            self.assertEqual(buf.getvalue().splitlines(), ["numpy", "scikit-learn", "torch"])

    def test_list_imports_numpy_variants_and_file_filtering(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            # Non-chapter files must be ignored
            self.write(
                root,
                "en/01-math/README.md",
                """
                # README

                ```python
                import ignored_readme_pkg
                ```
                """,
            )
            ch_t0 = self.write(
                root,
                "en/00-foundations/01-stdlib.md",
                """
                # T0 stdlib only

                ```python
                from __future__ import annotations
                import math
                import unicodedata
                from concurrent.futures import ProcessPoolExecutor

                print(math.isqrt(9))
                ```

                **Expected output**

                ```text
                3
                ```

                ```text
                import not_a_python_fence_pkg
                ```
                """,
            )
            ch_np = self.write(
                root,
                "en/01-math/01-numpy.md",
                """
                # T1 NumPy forms

                <!-- ci: no-output -->
                ```python
                import numpy
                import numpy as np
                import numpy.linalg as la
                from numpy import array
                from numpy.random import default_rng

                def make():
                    from numpy import zeros
                    return zeros(2)
                ```

                <!-- ci: skip: skipped block must not trigger pip install -->
                ```python
                import skipped_only_pkg
                ```
                """,
            )
            ch_ml = self.write(
                root,
                "ko/05-ml/01-ml.md",
                """
                # T2 + scikit-learn

                <!-- ci: no-output -->
                ```python
                from sklearn.linear_model import LogisticRegression
                from torch import nn
                ```
                """,
            )

            # Full repo scan detects numpy, scikit-learn, torch and ignores stdlib/skipped/text/README
            buf_all = io.StringIO()
            with redirect_stdout(buf_all):
                rc_all = check_book.main(["--root", str(root), "--list-imports"])
            self.assertEqual(rc_all, 0)
            self.assertEqual(buf_all.getvalue().splitlines(), ["numpy", "scikit-learn", "torch"])

            # Filtered to T0 chapter only -> empty output (no pip install needed)
            buf_t0 = io.StringIO()
            with redirect_stdout(buf_t0):
                rc_t0 = check_book.main(["--root", str(root), "--list-imports", str(ch_t0)])
            self.assertEqual(rc_t0, 0)
            self.assertEqual(buf_t0.getvalue().splitlines(), [])

            # Filtered to NumPy chapter only -> only numpy
            buf_np = io.StringIO()
            with redirect_stdout(buf_np):
                rc_np = check_book.main(["--root", str(root), "--list-imports", str(ch_np)])
            self.assertEqual(rc_np, 0)
            self.assertEqual(buf_np.getvalue().splitlines(), ["numpy"])

            # Filtered to ML chapter only -> scikit-learn and torch
            buf_ml = io.StringIO()
            with redirect_stdout(buf_ml):
                rc_ml = check_book.main(["--root", str(root), "--list-imports", str(ch_ml)])
            self.assertEqual(rc_ml, 0)
            self.assertEqual(buf_ml.getvalue().splitlines(), ["scikit-learn", "torch"])

    def test_smoke_test_pass_and_fail(self) -> None:
        with self.make_repo() as tmp:
            root = Path(tmp)
            self.write(
                root,
                "standards/REPRODUCIBILITY.md",
                """
                # Reproducibility

                ### Smoke test (required on each OS)

                ```python
                print("smoke test passed")
                ```
                """,
            )
            out = io.StringIO()
            with redirect_stdout(out):
                rc = check_book.main(["--root", str(root), "--smoke-test"])
            self.assertEqual(rc, 0)
            self.assertIn("smoke test passed", out.getvalue())

            # Failing smoke test (missing marker line)
            self.write(
                root,
                "standards/REPRODUCIBILITY.md",
                """
                # Reproducibility

                ### Smoke test (required on each OS)

                ```python
                print("something else")
                ```
                """,
            )
            out2, err2 = io.StringIO(), io.StringIO()
            with redirect_stdout(out2), redirect_stderr(err2):
                rc2 = check_book.main(["--root", str(root), "--smoke-test"])
            self.assertEqual(rc2, 1)
            self.assertIn("smoke test passed", err2.getvalue())

    def test_cli_list_checks_and_single_file_filter(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            rc = check_book.main(["--list-checks"])
        self.assertEqual(rc, 0)
        for name in check_book.ALL_CHECKS:
            self.assertIn(name, out.getvalue())

        with self.make_repo() as tmp:
            root = Path(tmp)
            clean = self.write(root, "en/00-test/01-ok.md", "# OK\n")
            self.write(root, "ko/00-test/01-ok.md", "# 확인\n")
            self.write(root, "en/00-test/02-bad.md", "> [!NOTE]\n> bad\n")
            out2, err2 = io.StringIO(), io.StringIO()
            with redirect_stdout(out2), redirect_stderr(err2):
                rc2 = check_book.main(
                    ["--root", str(root), "--check", "pages-syntax", "--file", str(clean)]
                )
            self.assertEqual(rc2, 0)
            self.assertEqual(out2.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
