import cauHinh from './cau_hinh.js';
import trangThai from './trang_thai.js';

export async function hienThi(root, {sdk, engine, signal, goc_tai_nguyen} = {}) {
  if (signal?.aborted) return () => {};
  if (engine?.ma && engine.ma !== 'e_tra_cuu') throw Error('Màn không đúng engine.');
  const controller = new AbortController(), doc = root.ownerDocument;
  const api = sdk ?? globalThis.KttCore.engine('e_tra_cuu', {signal:controller.signal});
  const cacMan = [];
  let daDung = false, luot = 0, manTrangThai, phamVi;
  function dung() {
    if (daDung) return;
    daDung = true; ++luot; controller.abort(); phamVi?.abort();
    signal?.removeEventListener('abort', dung);
    cacMan.forEach(man => man.unmount()); manTrangThai?.unmount();
    root.replaceChildren();
  }
  signal?.addEventListener('abort', dung, {once:true});
  root.replaceChildren(); root.classList.add('ktt-tra-cuu');
  const tao = (tag, cha, chu) => {
    const el = doc.createElement(tag);
    if (chu !== undefined) el.textContent = chu;
    cha.appendChild(el); return el;
  };
  const tabs = tao('div', root); tabs.className = 'tc-cac-the';
  tabs.setAttribute('role', 'tablist'); tabs.setAttribute('aria-label', 'Quản trị Tra cứu tài liệu');
  const cacThe = ['Cấu hình', 'Trạng thái bài đo'].map((ten, i) => {
    const nut = tao('button', tabs, ten), panel = tao('section', root);
    nut.type = 'button'; nut.id = `tc-the-${i}`;
    nut.setAttribute('role', 'tab'); nut.setAttribute('aria-controls', `tc-noi-dung-${i}`);
    panel.id = `tc-noi-dung-${i}`; panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', nut.id);
    return {nut, panel};
  });
  function chon(i) {
    if (daDung) return;
    cacThe.forEach(({nut, panel}, j) => {
      nut.setAttribute('aria-selected', String(i === j)); nut.tabIndex = i === j ? 0 : -1;
      panel.hidden = i !== j;
    });
  }
  cacThe.forEach(({nut}, i) => {
    nut.addEventListener('click', () => chon(i), {signal:controller.signal});
    nut.addEventListener('keydown', ev => {
      const j = ev.key === 'Home' ? 0 : ev.key === 'End' ? 1 :
        ['ArrowLeft','ArrowRight'].includes(ev.key) ? 1-i : null;
      if (j !== null) {ev.preventDefault(); chon(j); cacThe[j].nut.focus();}
    }, {signal:controller.signal});
  });
  chon(0);
  // SDK màn quản trị không cấp danh sách/chuyển pháp nhân. Dùng cửa đọc
  // có phạm vi tường minh đã phát hành; Core vẫn kiểm quyền mỗi yêu cầu.
  const panel = cacThe[1].panel, form = tao('form', panel);
  form.className = 'tc-the';
  tao('h2', form, 'Trạng thái bài đo');
  const label = tao('label', form, 'Mã pháp nhân tại Core');
  const input = tao('input', form); input.name = 'phap_nhan_id'; input.id = 'tc-phap-nhan';
  input.type = 'text'; input.required = true; input.maxLength = 36;
  input.placeholder = 'Mã UUID do quản trị viên Core cung cấp'; label.setAttribute('for', input.id);
  const help = tao('small', form, 'Nhập mã pháp nhân do Core cấp để xem bài đo. Core kiểm quyền trước mỗi lần đọc; màn chỉ đọc dữ liệu.');
  help.id = 'tc-phap-nhan-goi-y'; input.setAttribute('aria-describedby', help.id);
  const xem = tao('button', form, 'Xem bài đo'); xem.type = 'submit';
  const thongBao = tao('p', form, 'Chưa chọn pháp nhân.'); thongBao.setAttribute('role', 'status');
  const noiDung = tao('section', panel);
  form.addEventListener('submit', async ev => {
    ev.preventDefault();
    if (daDung) return;
    const lan = ++luot;
    phamVi?.abort(); phamVi = new AbortController();
    const tinHieu = phamVi.signal;
    manTrangThai?.unmount(); manTrangThai = null; noiDung.replaceChildren();
    const p = input.value.trim();
    if (!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(p)) {
      input.setAttribute('aria-invalid', 'true');
      thongBao.textContent = 'Mã pháp nhân: nhập đúng UUID do Core cấp.'; return;
    }
    input.setAttribute('aria-invalid', 'false');
    thongBao.textContent = 'Đang đọc bài đo…';
    try {
      const vung = tao('section', noiDung);
      const man = await trangThai(vung, {phapNhanId:p, signal:tinHieu});
      if (daDung || lan !== luot) {man.unmount(); return;}
      manTrangThai = man; thongBao.textContent = 'Phạm vi đọc là pháp nhân đã chọn.';
    } catch {
      if (!daDung && lan === luot) thongBao.textContent = 'Chưa đọc được bài đo. Kiểm tra quyền và đọc lại.';
    }
  }, {signal:controller.signal});
  try {
    const man = await cauHinh(cacThe[0].panel, {sdk:api, signal:controller.signal, goc_tai_nguyen});
    if (daDung) man.unmount(); else cacMan.push(man);
  } catch (loi) {dung(); throw loi;}
  return dung;
}
