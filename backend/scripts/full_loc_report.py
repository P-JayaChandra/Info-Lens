#!/usr/bin/env python3
"""Repository-wide verified LOC summary across backend, ai_engine, tests, and frontend."""

import json
import os
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = BACKEND_ROOT.parent
sys.path.insert(0, str(BACKEND_ROOT / "scripts"))
from loc_counter import scan_backend_directory  # type: ignore

FRONTEND_EXTS = {".js", ".jsx", ".ts", ".tsx", ".css"}
EXCLUDED = {"node_modules", ".git", "__pycache__", ".venv", "venv", "dist", "build"}


def count_nonblank_lines(root: Path, extensions: set[str]) -> tuple[int, int]:
    total_lines = 0
    file_count = 0
    if not root.exists():
        return 0, 0
    for cur, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in EXCLUDED and not d.startswith(".")]
        for name in sorted(files):
            if Path(name).suffix.lower() not in extensions:
                continue
            fpath = Path(cur) / name
            try:
                lines = fpath.read_text(encoding="utf-8", errors="ignore").splitlines()
            except OSError:
                continue
            nonblank = sum(1 for ln in lines if ln.strip())
            total_lines += nonblank
            file_count += 1
    return total_lines, file_count


def main() -> None:
    backend_stats = scan_backend_directory(BACKEND_ROOT)
    ai_loc, ai_files = count_nonblank_lines(REPO_ROOT / "ai_engine", {".py"})
    ai_test_loc, ai_test_files = count_nonblank_lines(REPO_ROOT / "tests", {".py"})
    fe_loc, fe_files = count_nonblank_lines(REPO_ROOT / "src", FRONTEND_EXTS)
    report = {
        "backend_verified_loc": backend_stats["total_verified_source_loc"],
        "backend_production_loc": backend_stats["production_source_loc"],
        "backend_test_loc": backend_stats["test_source_loc"],
        "backend_other_loc": backend_stats["other_source_loc"],
        "backend_files": backend_stats["total_files"],
        "ai_engine_nonblank_loc": ai_loc,
        "ai_engine_files": ai_files,
        "ai_engine_test_nonblank_loc": ai_test_loc,
        "ai_engine_test_files": ai_test_files,
        "frontend_nonblank_loc": fe_loc,
        "frontend_files": fe_files,
        "grand_total_loc": backend_stats["total_verified_source_loc"] + ai_loc + ai_test_loc + fe_loc,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
