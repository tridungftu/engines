import {nap} from './cau_hinh.js';

// Engine chỉ có một màn quản trị; trình soạn bộ thuộc màn module.
export async function hienThi(root, {sdk, engine, signal, goc_tai_nguyen} = {}) {
  if (signal?.aborted) return () => {};
  if (engine?.ma && engine.ma !== 'e_trich_xuat') throw Error('Màn không đúng engine.');
  const controller = new AbortController();
  const api = sdk ?? globalThis.KttCore.engine('e_trich_xuat', {signal:controller.signal});
  const panel = root.ownerDocument.createElement('section');
  root.replaceChildren(panel);
  let daDung = false, donMan;
  const dung = () => {
    if (daDung) return;
    daDung = true;
    controller.abort();
    donMan?.();
    signal?.removeEventListener('abort', dung);
    root.replaceChildren();
  };
  signal?.addEventListener('abort', dung, {once:true});
  try {
    donMan = await nap({goc:panel, sdk:api, signal:controller.signal, goc_tai_nguyen});
    if (daDung) donMan?.();
  } catch (loi) { dung(); throw loi; }
  return dung;
}
