#!/usr/bin/env python3
"""Read-only inventory of software and accelerator availability for E0."""

from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path


def run(label: str, command: list[str]) -> None:
    print(f"\n## {label}\n$ {' '.join(command)}")
    try:
        result = subprocess.run(command, check=False, text=True, capture_output=True)
    except OSError as exc:
        print(f"unavailable: {exc}")
        return
    print((result.stdout or result.stderr).strip() or f"exit status: {result.returncode}")


def main() -> None:
    print(f"Python: {sys.version.split()[0]} ({sys.executable})")
    run("pip", [sys.executable, "-m", "pip", "--version"])
    for executable, args in (("nvidia-smi", ["-L"]), ("nvcc", ["--version"]),
                             ("nsys", ["--version"]), ("ncu", ["--version"])):
        path = shutil.which(executable)
        if path:
            run(executable, [path, *args])
        else:
            print(f"\n## {executable}\nunavailable (not found on PATH)")

    print("\n## PyTorch")
    if importlib.util.find_spec("torch") is None:
        print("unavailable (PyTorch is not installed in this interpreter)")
    else:
        run("PyTorch runtime", [sys.executable, "-c", (
            "import torch; print('version:', torch.__version__); "
            "print('CUDA build:', torch.version.cuda); "
            "print('CUDA available:', torch.cuda.is_available()); "
            "print('device count:', torch.cuda.device_count()); "
            "[print(f'device {i}:', torch.cuda.get_device_properties(i)) "
            "for i in range(torch.cuda.device_count())]"
        )])

    hf_home = Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface"))
    hub = hf_home / "hub"
    matches = sorted(p.name for p in hub.glob("models--Qwen--Qwen3-0.6B*") if p.is_dir()) if hub.is_dir() else []
    print(f"\nHugging Face cache: {hf_home} ({'exists' if hf_home.exists() else 'not present'})")
    print(f"Qwen3-0.6B cache entry: {', '.join(matches) if matches else 'not found'}")


if __name__ == "__main__":
    main()
