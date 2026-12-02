#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
SDK_WHEEL=${1:-${KTT_SDK_WHEEL:-}}
if [ -z "$SDK_WHEEL" ] || [ ! -f "$SDK_WHEEL" ]; then
    echo "Cần truyền tệp wheel SDK 2.8.0 ở đối số thứ nhất." >&2
    exit 1
fi
WHEELHOUSE=${2:-$(dirname -- "$SDK_WHEEL")}
TMP_VENV=$(mktemp -d "${TMPDIR:-/tmp}/ktt-ai5-XXXXXX")
trap 'rm -rf -- "$TMP_VENV"' EXIT HUP INT TERM
export PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 PIP_DISABLE_PIP_VERSION_CHECK=1
"${PYTHON:-python3}" -m venv "$TMP_VENV/venv"
if [ -x "$TMP_VENV/venv/bin/python" ]; then
    PY="$TMP_VENV/venv/bin/python"
else
    PY="$TMP_VENV/venv/Scripts/python.exe"
fi
"$PY" -m pip install --no-index --no-deps "$SDK_WHEEL"
"$PY" -m pip install --no-index --find-links "$WHEELHOUSE" -r "$ROOT/e_hoi_ai/goi/e_hoi_ai/requirements.lock"
"$PY" "$ROOT/e_hoi_ai/tests/chay_demo_voi_local_gia.py"
