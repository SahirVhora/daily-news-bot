"""Offline syntax & lesson-state tests for integrated ai_ml_lesson.py."""

from __future__ import annotations

import py_compile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_ai_ml_lesson_module_compiles_and_tracks_day() -> None:
    module_path = ROOT / "ai_ml_lesson.py"
    state_path = ROOT / "ai_ml_current_day.txt"
    assert module_path.is_file()
    assert state_path.is_file()
    py_compile.compile(str(module_path), doraise=True)
    src = module_path.read_text(encoding="utf-8")
    assert "ai_ml_current_day.txt" in src
    assert "ai_ml_bot.log" in src
    day = state_path.read_text(encoding="utf-8").strip()
    assert day.isdigit()
