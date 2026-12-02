import mount from './cau_hinh.js';

export async function hienThi(root, {sdk, engine, signal, goc_tai_nguyen, ...tuyChon} = {}) {
  if (signal?.aborted) return {dung() {}};
  if (engine?.ma && engine.ma !== 'e_ocr') throw Error('Màn không đúng engine OCR.');
  const man = await mount(root, {...tuyChon, sdk, signal});
  if (!signal?.aborted) {
    const css = root.ownerDocument.createElement('link');
    css.rel = 'stylesheet';
    css.href = goc_tai_nguyen
      ? new URL('ui/style.css', goc_tai_nguyen).href
      : new URL('./style.css', import.meta.url).href;
    root.appendChild(css);
  }
  return {dung: man.destroy, destroy: man.destroy, refresh: man.refresh};
}
