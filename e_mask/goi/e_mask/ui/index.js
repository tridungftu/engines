import { taoMan } from './cau_hinh.js';

// Core cấp sdk đã gắn engine/signal. Chỉ cấu hình và metadata được bật;
// cửa xem tên gốc/biên nhận duyệt C-P4-06 chưa thuộc SDK 2.7/2.8.
export async function hienThi(root, {sdk, engine, signal, goc_tai_nguyen} = {}) {
  if (signal?.aborted) return () => {};
  if (engine?.ma && engine.ma !== 'e_mask') throw Error('Màn không đúng engine.');
  const controller = new AbortController(), doc = root.ownerDocument;
  const api = sdk ?? globalThis.KttCore.engine('e_mask', {signal: controller.signal});
  let daDung = false;
  const dung = () => {
    if (daDung) return;
    daDung = true; controller.abort();
    signal?.removeEventListener('abort', dung);
    root.replaceChildren(); root.classList.remove('mask-quan-tri');
  };
  signal?.addEventListener('abort', dung, {once: true});
  root.replaceChildren(); root.classList.add('mask-quan-tri');
  const tao = (ten, cha, chu = '') => {
    const e = doc.createElement(ten); e.textContent = chu; cha.append(e); return e;
  };
  const tabs = tao('div', root); tabs.className = 'mask-cac-the';
  tabs.setAttribute('role', 'tablist'); tabs.setAttribute('aria-label', 'Quản trị Che định danh');
  const cacThe = ['Cấu hình', 'Danh sách chờ duyệt'].map((ten, i) => {
    const nut = tao('button', tabs, ten), panel = tao('section', root);
    nut.type = 'button'; nut.id = `mask-the-${i}`;
    nut.setAttribute('role', 'tab'); nut.setAttribute('aria-controls', `mask-noi-dung-${i}`);
    panel.id = `mask-noi-dung-${i}`; panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', nut.id);
    return {nut, panel};
  });
  function chon(i) {
    cacThe.forEach(({nut, panel}, j) => {
      nut.setAttribute('aria-selected', String(i === j)); nut.tabIndex = i === j ? 0 : -1;
      panel.hidden = i !== j;
    });
  }
  cacThe.forEach(({nut}, i) => {
    nut.addEventListener('click', () => chon(i), {signal: controller.signal});
    nut.addEventListener('keydown', e => {
      const j = e.key === 'Home' ? 0 : e.key === 'End' ? 1 :
        ['ArrowLeft', 'ArrowRight'].includes(e.key) ? 1 - i : null;
      if (j !== null) { e.preventDefault(); chon(j); cacThe[j].nut.focus(); }
    }, {signal: controller.signal});
  });
  chon(0); cacThe[1].panel.className = 'mask-ui';
  try {
    const man = taoMan({goc: cacThe[0].panel, gocDuyet: cacThe[1].panel,
      sdk: api, document: doc, signal: controller.signal, goc_tai_nguyen});
    await man.nap();
  } catch (loi) { dung(); throw loi; }
  return dung;
}
