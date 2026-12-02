// MAN: DOM và KttCore giả theo API SDK 2.7; chỉ dữ liệu DEMO.
import assert from 'node:assert/strict';
import test from 'node:test';
import { napDiemVao } from './nap_module.mjs';
const { hienThi } = await napDiemVao();
const ID = 'a'.repeat(32), TEN = '<img src=x onerror=alert(1)> Công ty DEMO Ánh Dương';

class PhanTu {
  constructor(ten, document) {
    this.ten = ten; this.ownerDocument = document; this.children = []; this.textContent = '';
    this.value = ''; this.attributes = {}; this.events = new Map(); this.classes = new Set();
    this.classList = {add: c => this.classes.add(c), remove: c => this.classes.delete(c)};
  }
  append(...con) {
    for (const c of con) {
      if (c.parent) c.parent.children = c.parent.children.filter(e => e !== c);
      c.parent = this; this.children.push(c);
    }
  }
  replaceChildren(...con) { this.children = []; this.append(...con); }
  setAttribute(k, v) { this.attributes[k] = v; }
  addEventListener(k, v, {signal} = {}) {
    if (signal?.aborted) return;
    this.events.set(k, v);
    signal?.addEventListener('abort', () => this.events.delete(k), {once: true});
  }
  focus() { this.ownerDocument.activeElement = this; }
  async goi(k, e = {}) { return this.events.get(k)?.(e); }
  set innerHTML(v) { assert.fail('Cấm chèn HTML.'); }
}
const tatCa = e => [e, ...e.children.flatMap(tatCa)];
const chu = e => e.textContent + e.children.map(chu).join(' ');
const hen = () => { let xong; const doi = new Promise(r => {xong = r;}); return {doi, xong}; };
const tick = () => new Promise(r => setImmediate(r));
function giaLap() {
  const document = {createElement: t => new PhanTu(t, document)};
  const f = {root: new PhanTu('main', document), controller: new AbortController(),
    phien: 3, giaTri: {thoi_han_anh_xa_giay: 600}, doc: 0, ghi: [], tim: [], lenh: []};
  f.sdk = {
    cau_hinh: {
      async doc() {
        f.doc++; if (f.henDoc) await f.henDoc.doi;
        if (f.loiDoc) throw Error(TEN);
        return {gia_tri: {...f.giaTri}, phien_ban_cau_hinh: f.phien};
      },
      async luu(v, p) {
        f.ghi.push({v: {...v}, p}); if (f.henGhi) await f.henGhi.doi;
        if (f.loiGhi) throw f.loiGhi;
        assert.equal(p, f.phien); f.giaTri = {...v};
        return {phien_ban_cau_hinh: ++f.phien};
      },
    },
    ngan: {
      async tim(bang, loc, trang) {
        f.tim.push({bang, loc, trang}); assert.equal(bang, 'dinh_danh');
        assert.deepEqual(loc, {trang_thai: 'CHO_DUYET'}); assert.equal(trang.gioi_han, 100);
        if (f.henTim) await f.henTim.doi;
        if (f.loiTim) throw Error(TEN);
        return {danh_sach: trang.tiep ? [] : [{row_version: 1, gia_tri: {
          id_dinh_danh: ID, vung_du_lieu: 'DEMO', nhom: 'CONG_TY', trang_thai: 'CHO_DUYET',
          so_gap: 2, gia_tri_goc: null, gia_tri_chuan: null,
          gia_tri_goc_da_ma_hoa: true, gia_tri_chuan_da_ma_hoa: true,
        }}], tiep: trang.tiep ? null : 'trang-DEMO-2'};
      },
      ghi_lo() { assert.fail('Màn chỉ đọc ngăn.'); },
    },
    thao_tac(ma) { f.lenh.push(ma); assert.fail('Chưa có C-P4-06.'); },
  };
  f.mo = () => hienThi(f.root, {sdk: f.sdk, engine: {ma: 'e_mask'}, signal: f.controller.signal,
    goc_tai_nguyen: 'https://core.demo.invalid/assets/bam-DEMO/'});
  f.nut = ten => tatCa(f.root).find(e => e.ten === 'button' && e.textContent === ten);
  f.o = () => tatCa(f.root).find(e => e.ten === 'input');
  f.form = () => tatCa(f.root).find(e => e.ten === 'form');
  return f;
}

test('Điểm vào 2.7: hai thẻ, CSS gốc tài nguyên, metadata và cấu hình CAS', async () => {
  const f = giaLap(), dung = await f.mo();
  const tabs = tatCa(f.root).filter(e => e.attributes.role === 'tab');
  const panels = tatCa(f.root).filter(e => e.attributes.role === 'tabpanel');
  assert.equal(tabs.length, 2); assert.equal(panels[0].hidden, false); assert.equal(panels[1].hidden, true);
  assert.equal(f.o().value, '600'); assert.equal(f.doc, 1);
  assert.equal(tatCa(f.root).find(e => e.ten === 'link').href,
    'https://core.demo.invalid/assets/bam-DEMO/ui/cau_hinh.css');
  assert.match(chu(f.root), /MASKCT/); assert.match(chu(f.root), /Chờ Core/);
  assert.ok(!chu(f.root).includes(TEN)); assert.equal(f.nut('Duyệt'), undefined);
  assert.equal(f.nut('Xem tại Core'), undefined); assert.deepEqual(f.lenh, []);
  f.o().value = '700'; await f.form().goi('submit', {preventDefault() {}});
  assert.deepEqual(f.ghi, [{v: {thoi_han_anh_xa_giay: 700}, p: 3}]);
  await tabs[1].goi('click'); assert.equal(panels[1].hidden, false);
  await f.nut('Trang sau').goi('click'); await tick();
  assert.equal(f.tim[1].trang.tiep, 'trang-DEMO-2'); assert.equal(f.nut('Trang sau').disabled, true);
  let chan = false;
  await tabs[1].goi('keydown', {key: 'Home', preventDefault() {chan = true;}});
  assert.equal(chan, true); assert.equal(panels[0].hidden, false); assert.equal(f.root.ownerDocument.activeElement, tabs[0]);
  await tabs[0].goi('keydown', {key: 'ArrowRight', preventDefault() {}});
  assert.equal(tabs[1].attributes['aria-selected'], 'true');
  dung(); dung(); assert.equal(f.root.children.length, 0); assert.equal(tabs[0].events.size, 0);
});

test('CAS/lỗi nguồn: giữ đầu vào, không gửi lại hoặc lộ lỗi thô', async () => {
  const f = giaLap(); await f.mo(); f.o().value = '700'; f.loiGhi = {ma: 'CAU_HINH_XUNG_DOT', message: TEN};
  await f.form().goi('submit', {preventDefault() {}});
  assert.match(chu(f.root), /người khác sửa/); assert.equal(f.o().value, '700');
  assert.equal(f.nut('Lưu cấu hình').disabled, true);
  await f.form().goi('submit', {preventDefault() {}}); assert.equal(f.ghi.length, 1);
  assert.ok(!chu(f.root).includes(TEN));
});

test('Danh sách lỗi không khóa cấu hình, có thể tải lại', async () => {
  const f = giaLap(); f.loiTim = true; await f.mo();
  assert.equal(f.nut('Lưu cấu hình').disabled, false); assert.ok(!chu(f.root).includes(ID));
  assert.ok(!chu(f.root).includes(TEN)); f.loiTim = false;
  const panel = tatCa(f.root).find(e => e.id === 'mask-noi-dung-1');
  await tatCa(panel).find(e => e.ten === 'button' && e.textContent === 'Tải lại').goi('click'); await tick();
  assert.ok(chu(panel).includes(ID));
});

for (const loi of [false, true]) test(`Hủy lúc đang nạp, phản hồi muộn (${loi ? 'lỗi' : 'xong'}) không dựng lại màn`, async () => {
  const f = giaLap(); f.henDoc = hen(); f.henTim = hen(); f.loiDoc = f.loiTim = loi;
  const cho = f.mo(); f.controller.abort(); assert.equal(f.root.children.length, 0);
  f.henDoc.xong(); f.henTim.xong(); const dung = await cho;
  assert.equal(f.root.children.length, 0); dung();
});

for (const loai of ['doc', 'ghi', 'tim']) test(`Dọn màn khi ${loai} đang chạy, không cập nhật cây DOM cũ`, async () => {
  const f = giaLap(), dung = await f.mo();
  const cu = f.root.children.slice(), o = f.o(); let doi;
  if (loai === 'ghi') {
    f.henGhi = hen(); o.value = '700'; doi = f.form().goi('submit', {preventDefault() {}});
  } else if (loai === 'doc') {
    f.henDoc = hen(); doi = f.nut('Tải lại').goi('click');
  } else {
    f.henTim = hen(); doi = f.nut('Trang sau').goi('click');
  }
  const truoc = cu.map(chu).join(''); dung();
  f[loai === 'ghi' ? 'henGhi' : loai === 'doc' ? 'henDoc' : 'henTim'].xong(); await doi; await tick();
  assert.equal(cu.map(chu).join(''), truoc); assert.equal(f.root.children.length, 0);
});

test('Signal đã hủy và engine sai không gọi SDK', async () => {
  const f = giaLap(); f.controller.abort(); (await f.mo())(); assert.equal(f.doc, 0); assert.equal(f.tim.length, 0);
  await assert.rejects(hienThi(f.root, {sdk: f.sdk, engine: {ma: 'e_khac'}}), /không đúng engine/);
});

test('Nhánh KttCore tạo engine với signal và hủy khi dọn', async () => {
  const f = giaLap(); let signal;
  globalThis.KttCore = {engine(ma, opts) {assert.equal(ma, 'e_mask'); signal = opts.signal; return f.sdk;}};
  try {
    const dung = await hienThi(f.root); assert.equal(signal.aborted, false); dung(); assert.equal(signal.aborted, true);
  } finally { delete globalThis.KttCore; }
});

test('Gốc tài nguyên dạng đường dẫn cùng origin của Core nạp được CSS', async () => {
  const f = giaLap();
  const dung = await hienThi(f.root, {sdk: f.sdk, goc_tai_nguyen: '/api/v1/quan-tri/engine/e_mask/assets/bam-DEMO/'});
  assert.ok(tatCa(f.root).find(e => e.ten === 'link').href.endsWith(
    '/api/v1/quan-tri/engine/e_mask/assets/bam-DEMO/ui/cau_hinh.css'));
  dung();
});
