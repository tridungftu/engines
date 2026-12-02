import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import test from 'node:test';

const url = new URL('../../goi/e_trich_xuat/ui/', import.meta.url);
const moduleCauHinh = 'data:text/javascript;base64,' + Buffer.from(await readFile(new URL('cau_hinh.js',url),'utf8')).toString('base64');
const index = (await readFile(new URL('index.js',url),'utf8')).replace("'./cau_hinh.js'",JSON.stringify(moduleCauHinh));
const {hienThi} = await import('data:text/javascript;base64,'+Buffer.from(index).toString('base64'));

class PhanTu {
  constructor(ten,doc) { this.ten=ten; this.ownerDocument=doc; this.children=[]; this.listeners=new Map(); }
  append(...ds) { this.children.push(...ds); }
  replaceChildren(...ds) { this.children=ds; }
  setAttribute(k,v) { this[k]=v; }
  addEventListener(k,h) { this.listeners.set(k,h); }
  removeEventListener(k,h) { if(this.listeners.get(k)===h)this.listeners.delete(k); }
  async gui(k) { await this.listeners.get(k)?.({preventDefault(){}}); }
}
function gocMoi() {
  const doc={createElement(ten){return new PhanTu(ten,doc);}};
  return new PhanTu('root',doc);
}
const doc = async()=>({cau_hinh:{ngan_sach_token_vao_toi_da:24000},phien_ban_cau_hinh:7});

test('SDK được cấp có ưu tiên; abort dọn màn, listener và không nhận phản hồi lưu muộn',async()=>{
  const root=gocMoi(), ctl=new AbortController(); let tra, soLuu=0;
  const dung=await hienThi(root,{sdk:{cau_hinh:{doc,luu:()=>{soLuu++;return new Promise(ok=>tra=ok);}}},signal:ctl.signal});
  const form=root.children[0].children[0], o=form.children[1], nut=form.children[2], bao=form.children[3];
  assert.equal(o.value,'24000');
  const luu=form.gui('submit'); const cu=bao.textContent;
  ctl.abort(); assert.equal(root.children.length,0);
  assert.equal(form.listeners.size,0); assert.equal(o.listeners.size,0);
  assert.equal(form.children[7].listeners.size,0);
  tra({phien_ban_cau_hinh:8}); await luu;
  assert.equal(bao.textContent,cu); assert.equal(nut.disabled,true);
  await form.gui('submit'); assert.equal(soLuu,1); dung(); dung();
});

test('abort trong khi đọc bỏ kết quả muộn, dọn DOM trước khi chờ xong',async()=>{
  const root=gocMoi(), ctl=new AbortController(); let tra;
  const dangNap=hienThi(root,{sdk:{cau_hinh:{doc:()=>new Promise(ok=>tra=ok)}},signal:ctl.signal});
  const form=root.children[0].children[0], o=form.children[1], nut=form.children[2];
  ctl.abort(); assert.equal(root.children.length,0);
  tra(await doc()); const dung=await dangNap;
  assert.equal(o.value,'16000'); assert.equal(nut.disabled,true); assert.equal(form.listeners.size,0); dung();
});

test('signal đã hủy không đọc, không vẽ; sai engine bị từ chối',async()=>{
  const root=gocMoi(),ctl=new AbortController();ctl.abort();
  await hienThi(root,{signal:ctl.signal}); assert.equal(root.children.length,0);
  await assert.rejects(hienThi(root,{engine:{ma:'e_demo'}}),/không đúng engine/);
});

test('KttCore dự phòng nhận signal gắn với vòng đời màn',async()=>{
  const root=gocMoi(); let nhanSignal;
  globalThis.KttCore={engine(ma,{signal}){assert.equal(ma,'e_trich_xuat');nhanSignal=signal;return {cau_hinh:{doc}};}};
  try {
    const dung=await hienThi(root,{engine:{ma:'e_trich_xuat'}});
    assert.equal(nhanSignal.aborted,false);dung();assert.equal(nhanSignal.aborted,true);
    assert.equal(root.children.length,0);
  } finally { delete globalThis.KttCore; }
});

test('tải lại sau lỗi đọc phục hồi đúng cấu hình và CAS mới',async()=>{
  const root=gocMoi();let lan=0,daLuu;
  await hienThi(root,{sdk:{cau_hinh:{doc:async()=>{if(!lan++)throw Error('DEMO_CHI_TIET');return doc();},luu:async(v,p)=>{daLuu=[v,p];return {phien_ban_cau_hinh:8};}}}});
  const form=root.children[0].children[0];
  assert.equal(form.children[2].disabled,true);
  assert.doesNotMatch(form.children[3].textContent,/DEMO_CHI_TIET/);
  await form.children[7].gui('click');await form.gui('submit');
  assert.deepEqual(daLuu,[{ngan_sach_token_vao_toi_da:24000},7]);
});

test('thiếu phiên bản trong phản hồi đọc không cấp phép lưu bằng CAS null',async()=>{
  const root=gocMoi();let soLuu=0;
  await hienThi(root,{sdk:{cau_hinh:{doc:async()=>({cau_hinh:{}}),luu:async()=>{soLuu++;}}}});
  const form=root.children[0].children[0]; await form.gui('submit');
  assert.equal(form.children[2].disabled,true);assert.equal(soLuu,0);
});
