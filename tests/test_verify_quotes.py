"""verify_quotes.py — the quote audit that ships inside every generated skill.

引号即承诺: every quoted span in systematic-summary.md must be locatable in
the kept full_text.txt, and OCR noise in the text layer must not cause a false MISS.
"""

import importlib.util
import io
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True  # loading the script by path must not leave scripts/__pycache__
sys.path.insert(0, str(ROOT_DIR))

_SPEC = importlib.util.spec_from_file_location("verify_quotes", ROOT_DIR / "scripts" / "verify_quotes.py")
verify_quotes = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(verify_quotes)


def _run(tmp_path, summary, corpus):
    (tmp_path / "full_text.txt").write_text(corpus, encoding="utf-8")
    (tmp_path / "systematic-summary.md").write_text(summary, encoding="utf-8")
    out = io.StringIO()
    status = verify_quotes.verify([tmp_path / "systematic-summary.md"], [tmp_path / "full_text.txt"], out=out)
    return status, out.getvalue()


def test_verbatim_quotes_pass(tmp_path):
    status, report = _run(
        tmp_path,
        '- "第一处碾压是认知工作"；"AI不会停留在人类水平"\n- 无引号的转述不算\n',
        "第一处碾压是认知工作，而且……\nAI不会停留在人类水平。\n",
    )
    assert status == 0
    assert "checked 2" in report and "0 miss" in report


def test_misquote_fails_and_points_at_corpus_line(tmp_path):
    status, report = _run(tmp_path, '- "年化收入是一亿美元"\n', "第一行\n这位企业家的年化收入是一亿\n")
    assert status == 1
    assert "MISS systematic-summary.md:1: 年化收入是一亿美元" in report
    assert "closest: corpus line 2" in report


def test_ocr_variants_spaces_and_punctuation_do_not_miss(tmp_path):
    # ⼾ is a Kangxi radical for 戶, the source is letter-spaced, the quote is not.
    status, report = _run(tmp_path, '- "用户增长了一倍"\n', "⽤ ⼾ 增 长 了 ⼀ 倍\n")
    assert status == 0, report


def test_ellipsis_splits_a_span_into_pieces(tmp_path):
    status, report = _run(tmp_path, '- "规模定律……数据决定上限"\n', "规模定律成立。中间省略。数据决定上限。\n")
    assert status == 0
    assert "checked 2" in report


def test_curly_quotes_are_audited_code_fences_are_not(tmp_path):
    status, report = _run(
        tmp_path,
        '- “判断⼒比执行力重要”\n```text\n"代码块里的引号不检查"\n```\n',
        "判断力比执行力重要\n",
    )
    assert status == 0
    assert "checked 1" in report


def test_cli_defaults_and_missing_files(tmp_path):
    (tmp_path / "full_text.txt").write_text("正文", encoding="utf-8")
    (tmp_path / "systematic-summary.md").write_text('- "正文"\n', encoding="utf-8")
    assert verify_quotes.main(["--skill-dir", str(tmp_path)]) == 0
    (tmp_path / "systematic-summary.md").unlink()
    assert verify_quotes.main(["--skill-dir", str(tmp_path)]) == 2


def test_script_is_standalone_and_runs_with_sys_executable(tmp_path):
    script = ROOT_DIR / "scripts" / "verify_quotes.py"
    assert "book_to_skill" not in script.read_text(encoding="utf-8"), \
        "the copy inside a generated skill must not import the converter"
    (tmp_path / "full_text.txt").write_text("正文在这里", encoding="utf-8")
    (tmp_path / "systematic-summary.md").write_text('- "正文在这里"\n', encoding="utf-8")
    result = subprocess.run([sys.executable, str(script), "--skill-dir", str(tmp_path)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert "0 miss" in result.stdout
    assert not (ROOT_DIR / "scripts" / "__pycache__").exists()
