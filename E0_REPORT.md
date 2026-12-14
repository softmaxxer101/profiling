# E0 completion report

## Scope

This report covers E0 infrastructure only. No model inference or subsequent experiment was performed.

## Repository inspection and Git state

- Repository inspected: `/home/alis/Projects/profiling` (`softmaxxer101/profiling`, remote `origin`).
- Initial state: branch `main`, tracking `origin/main`, clean working tree.
- Initial HEAD: `22da3d5` (`first commit`).
- Existing tracked content: `README.md` (empty). It was preserved.
- Current execution environment is a restricted container and is not evidence about the user's RTX 3050 Omarchy host.

## Created structure and files

```text
.gitignore
E0_REPORT.md
README.md                       (existing, preserved)
docs/
  E0.md
src/
  inspect_environment.py
benchmarks/                     (reserved; E0 contains no benchmark)
config/                         (reserved)
experiments/
  logs/                         (reserved; generated records ignored)
  results/                      (reserved; generated results ignored)
reports/
  nsys/                         (NSys only)
  ncu/                          (NCU only)
tmp/
  profiler/                     (transient output, ignored)
```

Empty directories are retained with `.gitkeep` files. `.gitignore` excludes Python environment artifacts, model weights, transient logs/results, temporary output, and profiler report formats while preserving the directory placeholders.

## What was inspected and actually validated

Observed in this execution environment:

- Python: `3.14.10` at `/usr/bin/python3`.
- `python3 -m pip --version`: unavailable (`No module named pip`).
- `nvidia-smi` exists but fails to communicate with an NVIDIA driver.
- PyTorch is not installed in this interpreter (`ModuleNotFoundError`).
- `nvcc`, `nsys`, and `ncu` were not found on PATH; `/usr/bin/ncu` and `/usr/bin/nsys` do not exist.
- The default Hugging Face cache did not show a Qwen3-0.6B directory.
- RAM reported by the container: 15 GiB total, 9.2 GiB available at inspection time. Filesystem `/home`: 475 GiB total, 460 GiB available at inspection time.
- User identity was `alis` (uid 1000). NCU permissions were not validated; `sudo -n` could not run in the container because sudo ownership/configuration and `no new privileges` prevent elevation.
- Git state was checked before edits. No commit or push has been attempted yet.

These observations describe only this container, not the target local host.

## Still unvalidated on target hardware

The RTX 3050 model and 6 GB capacity, local driver and CUDA runtime, local Python/pip/PyTorch versions, CUDA compiler, PyTorch device visibility/properties, model cache contents, Nsight installation/version, NCU counter permissions and root path, and local disk/RAM are all unverified. No inference, profiler capture, or performance check was run.

## Exact local commands

Run from the repository root. These commands inspect state only; the NCU command checks the required root-preserving invocation and version, not a profile.

```bash
python3 --version
python3 -m pip --version
nvidia-smi
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
python3 -c 'import torch; print("PyTorch:", torch.__version__); print("PyTorch CUDA build:", torch.version.cuda); print("CUDA available:", torch.cuda.is_available()); print("device count:", torch.cuda.device_count()); [print(f"device {i}:", torch.cuda.get_device_properties(i)) for i in range(torch.cuda.device_count())]'
if command -v nvcc >/dev/null 2>&1; then nvcc --version; else echo "nvcc not installed/on PATH"; fi
python3 -c 'from pathlib import Path; p=Path.home()/".cache/huggingface/hub/models--Qwen--Qwen3-0.6B"; print("Qwen3-0.6B cache:", "present" if p.is_dir() else "not found", p)'
if command -v nsys >/dev/null 2>&1; then nsys --version; else echo "nsys not installed/on PATH"; fi
if command -v ncu >/dev/null 2>&1; then command -v ncu; ncu --version; else echo "ncu not installed/on PATH"; fi
# Inspect counter permissions using the installed Nsight Compute documentation/tool behavior.
ncu --query-metrics 2>&1 | head -40
# Check the mandated root-preserving NCU execution path; this only prints its version.
sudo env HOME="$HOME" PATH="$PATH" HF_HOME="$HOME/.cache/huggingface" /usr/bin/ncu --version
df -h .
free -h
python3 src/inspect_environment.py
```

The final NCU command assumes installation at `/usr/bin/ncu`, as requested. If local `command -v ncu` reports another path, substitute that absolute path. Do not use sudo for NSys unless local evidence and vendor instructions require it. Save the command outputs and date/host details in the experiment record format in `docs/E0.md`.

## Environment risks and limitations

- Nsight Compute may require administrator-enabled performance-counter access; root does not automatically guarantee access if the driver/security policy disallows it.
- The prescribed `/usr/bin/ncu` path may differ by installation method. Verify it before running.
- A model cache directory can be partial; this presence check does not validate files or model loading.
- Container-reported RAM and storage are not necessarily the host's effective resource limits.
- No software was installed, model downloaded, CUDA/driver configuration changed, or inference run.

## Git publication

- E0 commit: `9cc2c78701165d4dc4252af195cec070cc7a0dac` (`Add E0 inference performance lab infrastructure`).
- Push: succeeded to `origin/main`; remote `refs/heads/main` reports the same commit.
- The initial push omitted empty `docs/` and `src/` directory markers because they were not staged; those placeholders are included in a follow-up commit to retain the complete requested structure.
