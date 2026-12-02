import cauHinh from './cau_hinh.js';
import loiOCR from './loi_ocr.js';

export async function hienThi(root, {sdk, engine, signal, goc_tai_nguyen} = {}) {
  if (signal?.aborted) return () => {};
  if (engine?.ma && engine.ma !== 'e_doi_chieu') throw Error('Màn không đúng engine.');
  const controller = new AbortController(), doc = root.ownerDocument;
  const api = sdk ?? globalThis.KttCore.engine('e_doi_chieu', {signal:controller.signal});
  let daDung = false, phapNhanController;
  const dung = () => {
    if (daDung) return;
    daDung = true; controller.abort(); phapNhanController?.abort();
    signal?.removeEventListener('abort', dung);
    root.replaceChildren();
  };
  signal?.addEventListener('abort', dung, {once:true});
  root.replaceChildren(); root.classList.add('dc-quan-tri');
  const tao = (the, cha, chu) => {
    const el = doc.createElement(the);
    if (chu !== undefined) el.textContent = chu;
    cha.appendChild(el); return el;
  };
  const css = tao('link', root); css.rel = 'stylesheet';
  css.href = goc_tai_nguyen
    ? new URL('ui/quan_tri.css', new URL(goc_tai_nguyen, import.meta.url)).href
    : new URL('./quan_tri.css', import.meta.url).href;
  const tabs = tao('div', root); tabs.classList.add('dc-cac-the');
  tabs.setAttribute('role', 'tablist'); tabs.setAttribute('aria-label', 'Quản trị Đối chiếu bản ký');
  const cacThe = ['Cấu hình', 'Lỗi OCR thường gặp'].map((ten, i) => {
    const nut = tao('button', tabs, ten), panel = tao('section', root);
    nut.type = 'button'; nut.id = `dc-man-the-${i}`;
    panel.id = `dc-man-noi-dung-${i}`; panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', nut.id);
    nut.setAttribute('role', 'tab'); nut.setAttribute('aria-controls', panel.id);
    return {nut, panel};
  });
  function chon(i) {
    cacThe.forEach(({nut, panel}, j) => {
      nut.setAttribute('aria-selected', String(i === j)); nut.tabIndex = i === j ? 0 : -1;
      panel.hidden = i !== j;
    });
  }
  cacThe.forEach(({nut}, i) => {
    nut.addEventListener('click', () => chon(i), {signal:controller.signal});
    nut.addEventListener('keydown', ev => {
      const j = ev.key === 'Home' ? 0 : ev.key === 'End' ? 1 :
        ['ArrowLeft', 'ArrowRight'].includes(ev.key) ? 1-i : null;
      if (j !== null) {ev.preventDefault(); chon(j); cacThe[j].nut.focus();}
    }, {signal:controller.signal});
  });
  chon(0);
  const panel = cacThe[1].panel;
  tao('h2', panel, 'Danh mục lỗi OCR theo pháp nhân');
  tao('p', panel, 'Chỉ xem đề xuất. Nhập mã pháp nhân do Core cấp để đọc đúng danh mục; Core kiểm quyền cho mỗi lần đọc.');
  const form = tao('form', panel); form.classList.add('dc-phap-nhan'); form.noValidate = true;
  const label = tao('label', form, 'Mã pháp nhân');
  const ma = tao('input', label); ma.type = 'text'; ma.required = true;
  ma.placeholder = 'Ví dụ DEMO: 00000000-0000-0000-0000-000000000001';
  ma.setAttribute('aria-describedby', 'dc-man-huong-dan dc-man-loi');
  const nut = tao('button', form, 'Xem danh mục'); nut.type = 'submit';
  const help = tao('p', panel, 'Mã có 36 ký tự, gồm 5 nhóm theo mẫu 8-4-4-4-12. Lấy mã pháp nhân từ quản trị Core.'); help.id = 'dc-man-huong-dan';
  const bao = tao('p', panel, 'Chưa chọn pháp nhân.'); bao.id = 'dc-man-loi'; bao.setAttribute('role', 'status');
  const danhMuc = tao('div', panel);
  ma.addEventListener('input', () => {
    phapNhanController?.abort(); danhMuc.replaceChildren();
    bao.textContent = 'Nhấn Xem danh mục để đọc theo pháp nhân mới.';
  }, {signal:controller.signal});
  form.addEventListener('submit', async ev => {
    ev.preventDefault();
    if (daDung) return;
    phapNhanController?.abort(); danhMuc.replaceChildren();
    const id = ma.value.trim();
    if (!/^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(id)) {
      ma.setAttribute('aria-invalid', 'true'); bao.setAttribute('role', 'alert');
      bao.textContent = 'Mã pháp nhân chưa đúng. Nhập mã theo mẫu hướng dẫn.'; ma.focus(); return;
    }
    ma.setAttribute('aria-invalid', 'false');
    phapNhanController = new AbortController();
    const phien = phapNhanController;
    try {
      const scoped = globalThis.KttCore.engine('e_doi_chieu', {phap_nhan_id:id, signal:phien.signal});
      bao.setAttribute('role', 'status'); bao.textContent = 'Danh mục của pháp nhân đã chọn · Chỉ đọc';
      await loiOCR(danhMuc, undefined, {sdk:scoped, signal:phien.signal, nguCanhDaGan:true});
    } catch {
      if (daDung || phien.signal.aborted) return;
      bao.setAttribute('role', 'alert'); bao.textContent = 'Chưa đọc được danh mục. Kiểm tra pháp nhân và tải lại.';
    }
  }, {signal:controller.signal});
  try {
    await cauHinh(cacThe[0].panel, {sdk:api, signal:controller.signal});
  } catch (loi) {dung(); throw loi;}
  return dung;
}
