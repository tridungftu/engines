import test from 'node:test';
import assert from 'node:assert/strict';
import {hienThi} from '../../goi/e_tra_cuu/ui/index.js';
import {goc, coreGia, ban} from './ho_tro.js';

const P = '11111111-1111-4111-8111-111111111111';
const Q = '22222222-2222-4222-8222-222222222222';

test('Điểm vào Core: dùng sdk được cấp, hai thẻ và bàn phím, dọn lặp an toàn', async () => {
  const root = goc(), fake = coreGia();
  const dung = await hienThi(root, {sdk:fake.cong, engine:{ma:'e_tra_cuu'}});
  assert.deepEqual(fake.engines, []);
  const tabs = root.all().filter(n => n.role === 'tab');
  assert.deepEqual(tabs.map(n => n.textContent), ['Cấu hình', 'Trạng thái bài đo']);
  assert.equal(tabs[0]['aria-selected'], 'true');
  await tabs[0].listeners.get('keydown')({key:'ArrowRight', preventDefault() {}});
  assert.equal(tabs[1]['aria-selected'], 'true');
  assert.equal(root.ownerDocument.activeElement, tabs[1]);
  await root.nut('Cấu hình').fire('click');
  assert.equal(tabs[0]['aria-selected'], 'true');
  await root.all().find(n => n.tagName === 'form' && !n.children.includes(root.ten('phap_nhan_id'))).fire('submit');
  assert.equal(fake.luu.length, 1);
  dung(); dung(); assert.equal(root.textContent, '');
});

test('Mã engine sai bị từ chối; signal đã hủy không đọc cấu hình', async () => {
  const fake = coreGia(), controller = new AbortController(); controller.abort();
  await assert.rejects(() => hienThi(goc(), {sdk:fake.cong, engine:{ma:'e_khac'}}), /không đúng engine/);
  fake.cong.cau_hinh.doc = () => {throw Error('Không được đọc');};
  const root = goc(); const dung = await hienThi(root, {sdk:fake.cong, signal:controller.signal});
  dung(); assert.equal(root.textContent, '');
});

test('Fallback KttCore nhận signal; abort trong lúc đọc không vẽ lại', async t => {
  const fake = coreGia(), root = goc(), controller = new AbortController();
  const cu = globalThis.KttCore; t.after(() => {globalThis.KttCore = cu;});
  let resolve, nhan;
  fake.cong.cau_hinh.doc = () => new Promise(r => {resolve = r;});
  globalThis.KttCore = {engine(ma, opts) {assert.equal(ma, 'e_tra_cuu'); nhan = opts.signal; return fake.cong;}};
  const pending = hienThi(root, {signal:controller.signal});
  controller.abort(); assert.equal(nhan.aborted, true); assert.equal(root.textContent, '');
  resolve({cau_hinh:{},phien_ban_cau_hinh:0});
  (await pending)(); assert.equal(root.textContent, '');
});

test('Trạng thái: chọn phạm vi tường minh, đúng API 2.7, đọc ID Core, không ghi', async t => {
  const root = goc(), fake = coreGia({phap_nhan:[P], cacBan:[ban(P)]}), cacPhamVi = [];
  const cu = globalThis.KttCore; t.after(() => {globalThis.KttCore = cu;});
  globalThis.KttCore = {engine(ma, opts) {cacPhamVi.push(opts); return fake.KttCore.engine(ma, opts);}};
  const dung = await hienThi(root, {sdk:fake.cong});
  await root.nut('Trạng thái bài đo').fire('click');
  const input = root.ten('phap_nhan_id'), form = root.all().find(n => n.tagName === 'form' && n.children.includes(input));
  input.value = 'sai-DEMO'; await form.fire('submit');
  assert.equal(cacPhamVi.length, 0); assert.match(root.textContent, /nhập đúng UUID/);
  input.value = P; await form.fire('submit');
  assert.equal(cacPhamVi[0].phap_nhan_id, P);
  assert.equal(fake.goi[0][2].gioi_han, 100);
  await root.nut('Xem chi tiết bài đo').fire('click');
  assert.equal(fake.goi.at(-1)[0], 'doc');
  assert.equal(typeof fake.goi.at(-1)[2], 'string');
  assert.equal(fake.luu.length, 0);
  assert.match(root.textContent, /Đã đọc bài đo DEMO/);
  dung(); assert.equal(cacPhamVi[0].signal.aborted, true);
});

test('Đổi phạm vi khi đọc chậm hủy phạm vi cũ, không xóa hoặc vẽ lẫn màn mới', async t => {
  const root = goc(), fake = coreGia(), cu = globalThis.KttCore;
  t.after(() => {globalThis.KttCore = cu;});
  let resolve, signalCu;
  globalThis.KttCore = {engine(ma, opts) {
    if (opts.phap_nhan_id === P) {signalCu = opts.signal; return {ngan:{tim:() => new Promise(r => {resolve = r;})}};}
    return {ngan:{tim:async () => ({danh_sach:[ban(Q).gia_tri],tiep:null})}};
  }};
  const dung = await hienThi(root, {sdk:fake.cong});
  const input = root.ten('phap_nhan_id'), form = root.all().find(n => n.tagName === 'form' && n.children.includes(input));
  input.value = P; const pending = form.fire('submit');
  input.value = Q; await form.fire('submit');
  assert.equal(signalCu.aborted, true);
  resolve({danh_sach:[ban(P).gia_tri],tiep:null}); await pending;
  assert.equal(root.all().filter(n => n.tagName === 'h3' && n.textContent === 'Bài đo DEMO').length, 1);
  assert.match(root.textContent, /Đã đọc bài đo DEMO/);
  dung();
});

test('Thu quyền hoặc lỗi Core không phản chiếu thông báo riêng ra màn', async t => {
  const root = goc(), fake = coreGia(), cu = globalThis.KttCore;
  t.after(() => {globalThis.KttCore = cu;});
  globalThis.KttCore = {engine() {return {ngan:{tim:async () => {throw {status:403,message:'DEMO-NOI-DUNG-RIENG'};}}};}};
  const dung = await hienThi(root, {sdk:fake.cong});
  const input = root.ten('phap_nhan_id'), form = root.all().find(n => n.tagName === 'form' && n.children.includes(input));
  input.value = P; await form.fire('submit');
  assert.match(root.textContent, /Chưa đọc được bài đo/);
  assert.doesNotMatch(root.textContent, /DEMO-NOI-DUNG-RIENG/);
  dung();
});
