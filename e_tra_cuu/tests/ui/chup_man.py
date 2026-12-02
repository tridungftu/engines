"""Chụp mã màn MAN với KttCore giả, chỉ DEMO; không chạy Core thật."""
from pathlib import Path

from playwright.sync_api import sync_playwright


def main():
    engine = Path(__file__).resolve().parents[2]
    dich = engine / "docs/anh-man"
    dich.mkdir(parents=True, exist_ok=True)
    url = Path(__file__).with_name("xem_man.html").as_uri()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--allow-file-access-from-files", "--disable-background-networking"])
        for ten, rong, cao, query in [
            ("cau-hinh-rong", 1100, 850, ""),
            ("cau-hinh-hep", 390, 1120, ""),
            ("trang-thai-rong", 1100, 1100, "?trang_thai"),
            ("trang-thai-hep", 390, 1500, "?trang_thai"),
        ]:
            page = browser.new_page(viewport={"width":rong, "height":cao}, device_scale_factor=1)
            loi = []
            page.on("pageerror", lambda e: loi.append(str(e)))
            page.goto(url + query)
            page.wait_for_selector('html[data-ket-qua="da-dung-bang-KttCore-gia"]')
            if query:
                page.get_by_text("Đã đọc bài đo DEMO.", exact=True).wait_for()
            else:
                page.get_by_text("Đã đọc cấu hình.", exact=True).wait_for()
            assert not loi, loi
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.screenshot(path=str(dich / (ten + ".png")), full_page=True)
            page.close()
        browser.close()
    print("[ĐẠT] 4 ảnh DEMO rộng/hẹp, hai thẻ; không lỗi trang hoặc tràn ngang.")


if __name__ == "__main__":
    main()
