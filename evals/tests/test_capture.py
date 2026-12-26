import json
from pathlib import Path
import sys
import subprocess
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from capture import capture


FAKE_BROWSER = r'''#!/bin/sh
# One invocation per real browser command; avoid starting a Python interpreter
# merely to record argv and write deterministic fake responses.
set -eu
[ "$1" = --session ]
[ "$3" = --json ]
printf '%s\0' "$@" '' >> "$0.log"
case "$4" in
    screenshot) printf 'fake image' > "$5" ;;
    a11y)
        case "$0" in
            *failing*) printf '%s\n' '{"success":false,"error":"audit unavailable"}'; exit 0 ;;
        esac
        ;;
esac
printf '%s\n' '{"success":true,"data":{"test":true}}'
'''


def browser_calls(browser):
    # NUL-delimited argv records retain spaces and other literal argument text.
    raw = browser.with_suffix(".log").read_bytes()
    return [record.decode().split("\0") for record in raw.split(b"\0\0") if record]


class CaptureTests(unittest.TestCase):
    def test_cli_refuses_changed_outcome_before_browser_launch(self):
        from harness import hashes, write_json
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            root = run / "workspace"
            root.mkdir()
            (root / "index.html").write_text("<h1>Original</h1>")
            logs = run / "cases" / "example"
            logs.mkdir(parents=True)
            write_json(logs / "result.json", {"workspace": str(root), "after": hashes(root)})
            (root / "index.html").write_text("<h1>Unrelated edit</h1>")
            browser = run / "working"
            browser.write_text(FAKE_BROWSER)
            browser.chmod(0o755)
            result = subprocess.run([sys.executable, str(Path(__file__).resolve().parents[1] / "capture.py"),
                str(run), "--case", "example", "--phase", "after", "--browser", str(browser)],
                capture_output=True, text=True, timeout=60)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(browser.with_suffix(".log").exists())
            (root / "index.html").write_text("<h1>Original</h1>")
            restored = subprocess.run(result.args, capture_output=True, text=True, timeout=60)
            self.assertEqual(restored.returncode, 0, restored.stderr)
            self.assertTrue((logs / "browser-after/capture.json").exists())

    def test_capture_and_error_cleanup(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture = root / "fixture"
            fixture.mkdir()
            (fixture / "index.html").write_text("<h1>Fixture</h1>")
            for name in ["working", "failing"]:
                browser = root / name
                browser.write_text(FAKE_BROWSER)
                browser.chmod(0o755)
                output = root / (name + "-output")
                if name == "working":
                    result = capture(fixture, output, str(browser), True)
                    self.assertEqual(result["status"], "captured")
                    self.assertEqual(len(list(output.glob("*.png"))), 4)
                else:
                    with self.assertRaises(RuntimeError):
                        capture(fixture, output, str(browser))
                    result = json.loads((output / "capture.json").read_text())
                    self.assertEqual(result["status"], "error")
                calls = browser_calls(browser)
                self.assertEqual(calls[-1][-1], "close")
                self.assertEqual(len({call[1] for call in calls}), 1)
                expected = ["set", "open", "eval", "screenshot"] * 3
                if name == "working":
                    expected += ["set", "open", "eval", "eval", "screenshot"]
                else:
                    self.assertIn("audit unavailable", result["error"])
                self.assertEqual([call[3] for call in calls], expected + ["set", "open", "a11y", "close"])
                self.assertEqual([call[5] for call in calls if call[3:5] == ["set", "viewport"]],
                                 ["320", "640", "1280"] + (["320"] if name == "working" else []) + ["640"])


if __name__ == "__main__":
    unittest.main()
