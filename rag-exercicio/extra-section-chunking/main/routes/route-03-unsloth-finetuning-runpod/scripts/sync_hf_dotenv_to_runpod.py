"""Copy a local .env (HF token) to a RunPod path over scp — without printing secrets.

Usage (PowerShell, from anywhere):

  python extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/scripts/sync_hf_dotenv_to_runpod.py ^
    --local-env C:\\path\\to\\.env ^
    --ssh-host 69.30.85.65 --ssh-port 22133 --ssh-user root ^
    --identity C:\\Users\\YOU\\.ssh\\id_ed25519 ^
    --remote-path /workspace/route-03-unsloth-finetuning-runpod/.env

Requires OpenSSH `scp` on PATH (Windows optional feature).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


def ensure_hf_token_present(env_path: Path) -> None:
    text = env_path.read_text(encoding="utf-8")
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line.removeprefix("export ").strip()
        m = re.match(r"^(HF_TOKEN|HUGGINGFACE_HUB_TOKEN)=(.*)$", line)
        if not m:
            continue
        val = m.group(2).strip().strip('"').strip("'")
        if val:
            return
    raise SystemExit(
        f"No HF_TOKEN / HUGGINGFACE_HUB_TOKEN found in {env_path} (non-empty value required)."
    )


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--local-env", type=Path, required=True, help="Path to local .env (gitignored)")
    p.add_argument("--ssh-host", required=True)
    p.add_argument("--ssh-port", type=int, required=True)
    p.add_argument("--ssh-user", default="root")
    p.add_argument("--identity", type=Path, required=True)
    p.add_argument(
        "--remote-path",
        required=True,
        help="Remote destination path, e.g. /workspace/route-03-unsloth-finetuning-runpod/.env",
    )
    args = p.parse_args()

    if not args.local_env.is_file():
        raise SystemExit(f"Missing local env file: {args.local_env}")
    if not args.identity.is_file():
        raise SystemExit(f"Missing SSH private key: {args.identity}")

    ensure_hf_token_present(args.local_env)

    target = f"{args.ssh_user}@{args.ssh_host}:{args.remote_path}"
    cmd = [
        "scp",
        "-P",
        str(args.ssh_port),
        "-i",
        str(args.identity),
        str(args.local_env),
        target,
    ]
    print("Running:", " ".join(cmd[:6]), "... <local-env> ->", target, flush=True)
    subprocess.run(cmd, check=True)
    print("OK: uploaded .env to remote (contents not echoed).", flush=True)
    print(
        "On the Pod, run non-interactive login:\n"
        "  set -a; source /workspace/route-03-unsloth-finetuning-runpod/.env; set +a\n"
        "  huggingface-cli login --token \"$HF_TOKEN\" --add-to-git-credential-store\n"
        "  hf auth whoami",
        flush=True,
    )


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        raise SystemExit(e.returncode) from e
