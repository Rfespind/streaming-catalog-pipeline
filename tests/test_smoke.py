"""Smoke Test"""

import subprocess
import sys
from streamlit.testing.v1 import AppTest


def test_pipeline_runs():
    result = subprocess.run(
        [sys.executable, "code/pipeline.py"],
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert result.returncode == 0, result.stderr
    assert "Saved" in result.stdout


def test_app_runs():
    at = AppTest.from_file("code/app.py", default_timeout=30).run()
    assert not at.exception
    assert len(at.metric) == 3 
