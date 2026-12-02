import cauHinh from './cau_hinh.js';
import congCloud from './cloud.js';

// Core cấp sdk đã gắn engine và signal. Nhánh KttCore dành cho nơi nạp độc lập.
export async function hienThi(root, {sdk, engine, signal, goc_tai_nguyen} = {}) {
  if (signal?.aborted) return () => {};
  if (engine?.ma && engine.ma !== 'e_hoi_ai') throw Error('Màn không đúng engine.');
  const controller = new AbortController(), doc = root.ownerDocument;
  const api = sdk ?? globalThis.KttCore.engine('e_hoi_ai', {signal:controller.signal});
  let daDung = false;
  const dung = () => {
    if (daDung) return;
    daDung = true; controller.abort();
    signal?.removeEventListener('abort', dung);
    root.replaceChildren();
  };
  signal?.addEventListener('abort', dung, {once:true});
  root.replaceChildren(); root.classList.add('ktt-quan-tri-ai');
  const tao = (the, cha, chu) => {
    const el = doc.createElement(the); if (chu) el.textContent = chu;
    cha.appendChild(el); return el;
  };
  const tabs = tao('div', root); tabs.classList.add('cac-the');
  tabs.setAttribute('role', 'tablist'); tabs.setAttribute('aria-label', 'Cấu hình Hỏi AI');
  const cacThe = ['Máy AI', 'Cloud AI'].map((ten, i) => {
    const nut = tao('button', tabs, ten), panel = tao('section', root);
    nut.type = 'button'; nut.id = `ktt-ai-the-${i}`;
    panel.id = `ktt-ai-noi-dung-${i}`; panel.setAttribute('role', 'tabpanel');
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
        ['ArrowLeft','ArrowRight'].includes(ev.key) ? 1-i : null;
      if (j !== null) { ev.preventDefault(); chon(j); cacThe[j].nut.focus(); }
    }, {signal:controller.signal});
  });
  chon(0);
  try {
    await Promise.all([
      cauHinh(cacThe[0].panel, {sdk:api, signal:controller.signal, goc_tai_nguyen}),
      congCloud(cacThe[1].panel, {sdk:api, signal:controller.signal, goc_tai_nguyen}),
    ]);
  } catch (loi) { dung(); throw loi; }
  return dung;
}
