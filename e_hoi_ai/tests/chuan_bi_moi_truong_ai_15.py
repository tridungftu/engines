"""Sao phụ thuộc kiểm thử đã cài trên máy vào venv, hoàn toàn offline.

Chạy bằng Python hệ thống sau khi cài wheel SDK bằng pip --no-index --no-deps.
Không sao SDK, không sửa môi trường nguồn; phiên bản phải khớp lock kiểm thử.
"""
from importlib.metadata import distribution
from pathlib import Path
import shutil


def main():
    goc = Path(__file__).resolve().parents[2]
    dich = goc / ".venv" / "Lib" / "site-packages"
    if not dich.is_dir():
        raise SystemExit("Cần tạo .venv trong worktree trước.")
    for dong in Path(__file__).with_name("requirements.lock").read_text(encoding="utf-8").splitlines():
        if not dong or dong.startswith("#"):
            continue
        ten, phien_ban = dong.split("==")
        ban = distribution(ten)
        if ban.version != phien_ban:
            raise SystemExit(f"Phụ thuộc {ten} không khớp bản ghim kiểm thử.")
        for muc in ban.files or []:
            # Không sao scripts hay dữ liệu nằm ngoài site-packages.
            if ".." in muc.parts:
                continue
            nguon = Path(ban.locate_file(muc))
            if nguon.is_file() and nguon.suffix != ".pyc":
                tep = dich / str(muc)
                tep.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(nguon, tep)
        print(f"[ĐẠT] Phụ thuộc offline {ten} {phien_ban}.")


if __name__ == "__main__":
    main()
