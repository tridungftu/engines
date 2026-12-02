"""Chụp màn MAN bằng Chromium headless, chỉ KttCore giả/DEMO trên loopback.

Chạy từ repo: .venv/Scripts/python e_mask/tests/chup_man_demo.py
Cần Playwright và Chromium đã có trên máy kiểm; không tải gói hoặc gọi ngoài.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright


GOC = Path(__file__).resolve().parents[2]
ANH = GOC / 'e_mask/docs/anh-man'


class MayDemo(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    ANH.mkdir(parents=True, exist_ok=True)
    may = ThreadingHTTPServer(('127.0.0.1', 0), partial(MayDemo, directory=str(GOC)))
    luong = Thread(target=may.serve_forever, daemon=True)
    luong.start()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            try:
                for ten, rong, cao in [('rong', 1440, 1100), ('hep', 390, 844)]:
                    page = browser.new_page(viewport={'width': rong, 'height': cao}, device_scale_factor=1)
                    loi = []
                    page.on('pageerror', lambda err: loi.append(str(err)))
                    page.route('**/*', lambda route: route.continue_()
                               if route.request.url.startswith(f'http://127.0.0.1:{may.server_port}/')
                               else route.abort())
                    page.goto(f'http://127.0.0.1:{may.server_port}/e_mask/tests/ui/xem_thu.html')
                    page.wait_for_function("document.title === 'Đã dựng DEMO MAN e_mask'")
                    page.get_by_text('Đã tải cấu hình.', exact=True).wait_for()
                    page.get_by_label('Thời hạn ánh xạ trong RAM (giây)').fill('700')
                    page.get_by_role('button', name='Lưu cấu hình', exact=True).click()
                    page.get_by_text('Đã lưu cấu hình. Áp dụng cho chuỗi mới.', exact=True).wait_for()
                    page.get_by_role('button', name='Tải lại', exact=True).first.click()
                    assert page.get_by_label('Thời hạn ánh xạ trong RAM (giây)').input_value() == '700'
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                    page.screenshot(path=str(ANH / f'cau-hinh-{ten}.png'), full_page=True)
                    page.get_by_role('tab', name='Danh sách chờ duyệt', exact=True).click()
                    page.get_by_role('heading', name='Danh sách chờ duyệt', exact=True).wait_for()
                    assert page.get_by_role('button', name='Duyệt', exact=True).count() == 0
                    assert page.get_by_role('button', name='Xem tại Core', exact=True).count() == 0
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                    page.screenshot(path=str(ANH / f'cho-duyet-{ten}.png'), full_page=True)
                    assert not loi, 'Màn DEMO có lỗi JavaScript.'
                    page.close()
                print('[ĐẠT] Chromium DEMO: lưu/tải CAS, hai thẻ, không tràn ngang; 4 ảnh rộng/hẹp.')
            finally:
                browser.close()
    finally:
        may.shutdown()
        may.server_close()
        luong.join(timeout=5)


if __name__ == '__main__':
    main()
