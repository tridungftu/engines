// Điểm vào thật, DOM/KttCore giả theo SDK 2.7; chỉ dữ liệu DEMO.
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import test from 'node:test';
import {hienThi} from '../../goi/e_doi_chieu/ui/index.js';

const schema = JSON.parse(await readFile(new URL('../../goi/e_doi_chieu/cau_hinh.schema.json', import.meta.url)));
const CH = schema.examples[0], ID = '00000000-0000-0000-0000-000000000001';
globalThis.fetch = () => assert.fail('Không gọi mạng');
class E {
  constructor(the, doc) {
    Object.assign(this, {the, ownerDocument:doc, con:[], tt:{}, sk:{}, value:'', _chu:''});
    this.classList = {add(){}};
  }
  set textContent(v) {this._chu = String(v); this.con = [];}
  get textContent() {return this._chu;}
  appendChild(e) {this.con.push(e); return e;}
  replaceChildren() {this.con = []; this._chu = '';}
  setAttribute(k,v) {this.tt[k] = v;}
  addEventListener(k,f,{signal}={}) {
    this.sk[k] = ev => {if (!signal?.aborted) return f(ev);};
  }
  focus() {this.focused = true;}
  async goi(k, key) {await this.sk[k]?.({key, preventDefault(){}});}
}
const all = e => [e, ...e.con.flatMap(all)];
const chu = e => e.textContent + e.con.map(chu).join(' ');
const tim = (r,the,ten) => all(r).find(e => e.the === the && (!ten || e.textContent === ten));
const tabs = r => all(r).filter(e => e.tt.role === 'tab');
const panels = r => all(r).filter(e => e.tt.role === 'tabpanel');
const tre = () => {let xong; const p = new Promise(r => {xong=r;}); return {p,xong};};
async function dung({doc, luu, tim:timNg, injected=true}={}) {
  const d = {createElement:t => new E(t,d)}, r = new E('main',d), calls=[];
  let rv=7;
  const api={cau_hinh:{
    doc:doc ?? (async()=>({cau_hinh:structuredClone(CH),phien_ban_cau_hinh:rv})),
    luu:luu ?? (async(v,ver)=>{calls.push({v,ver}); assert.equal(ver,rv); return {phien_ban_cau_hinh:++rv};}),
  },ngan:{tim:timNg ?? (async(bang,loc,trang)=>{
    calls.push({bang,loc,trang}); return {danh_sach:[],tiep:null};
  })}};
  globalThis.KttCore={engine(ma,options){assert.equal(ma,'e_doi_chieu'); calls.push({options}); return api;}};
  const controller=new AbortController();
  const p=hienThi(r,{...(injected?{sdk:api}:{}),engine:{ma:'e_doi_chieu'},signal:controller.signal,goc_tai_nguyen:'/assets/DEMO/'});
  return {r,calls,controller,p};
}
test('Hai thẻ, CSS tài nguyên và dùng SDK đã cấp; chuyển thẻ bằng phím',async()=>{
  const {r,calls,p}=await dung(); const stop=await p;
  assert.deepEqual(tabs(r).map(e=>e.textContent),['Cấu hình','Lỗi OCR thường gặp']);
  assert.equal(calls.length,0); assert.equal(panels(r)[1].hidden,true);
  assert.match(tim(r,'link').href,/\/assets\/DEMO\/ui\/quan_tri.css$/);
  await tabs(r)[0].goi('keydown','ArrowRight');
  assert.equal(panels(r)[1].hidden,false); assert.equal(tabs(r)[1].focused,true);
  await tabs(r)[1].goi('keydown','Home'); assert.equal(panels(r)[0].hidden,false);
  stop(); stop(); assert.equal(r.con.length,0);
});
test('Thiếu SDK dùng KttCore với signal; signal đã hủy không dựng màn',async()=>{
  const {r,calls,p,controller}=await dung({injected:false}); await p;
  assert.equal(calls[0].options.signal.aborted,false);
  controller.abort(); assert.equal(calls[0].options.signal.aborted,true); assert.equal(r.con.length,0);
  await hienThi(r,{signal:controller.signal}); assert.equal(r.con.length,0);
  await assert.rejects(hienThi(r,{engine:{ma:'e_khac'}}),/không đúng engine/);
});
test('Cấu hình qua điểm vào giữ CAS, tranh chấp và khóa lưu tới khi đọc lại',async()=>{
  let lan=0; const {r,p,calls}=await dung({luu:async()=>{if(!lan++)throw {status:409};return {phien_ban_cau_hinh:8};}}); await p;
  const form=tim(panels(r)[0],'form');
  await form.goi('submit'); assert.match(chu(r),/người khác sửa/);
  assert.equal(tim(r,'button','Lưu cấu hình').disabled,true);
  await tim(r,'button','Tải lại cấu hình').goi('click');
  await form.goi('submit'); assert.match(chu(r),/Đã lưu cấu hình cho việc mới/);
  assert.equal(calls.length,0);
});
test('Danh mục yêu cầu UUID, gắn pháp nhân rõ ràng; phân trang đúng ba tham số',async()=>{
  let lan=0; const {r,calls,p}=await dung({tim:async(bang,loc,trang)=>{
    calls.push({bang,loc,trang});return {danh_sach:[],tiep:++lan===1?'DEMO-cursor':null};
  }}); await p;
  const panel=panels(r)[1], ma=tim(panel,'input'), form=tim(panel,'form');
  assert.equal(calls.length,0); ma.value='DEMO-sai'; await form.goi('submit');
  assert.equal(calls.length,0); assert.match(chu(panel),/chưa đúng/);
  ma.value=ID; await form.goi('submit');
  assert.equal(calls[0].options.phap_nhan_id,ID);
  assert.deepEqual(calls[1],{bang:'loi_ocr_de_xuat',loc:{},trang:{gioi_han:100,tiep:null}});
  await tim(panel,'button','Xem trang tiếp').goi('click');
  assert.equal(calls[2].trang.tiep,'DEMO-cursor');
});
test('Đổi pháp nhân hủy lượt cũ; phản hồi muộn không vẽ dữ liệu cũ',async()=>{
  const cho=tre(); const {r,calls,p}=await dung({tim:()=>cho.p}); await p;
  const panel=panels(r)[1], ma=tim(panel,'input'), form=tim(panel,'form');
  ma.value=ID; const doc=form.goi('submit'); const old=calls[0].options.signal;
  ma.value=ID.slice(0,-1)+'2'; await ma.goi('input'); assert.equal(old.aborted,true);
  cho.xong({danh_sach:[{gia_tri:{noi_dung:JSON.stringify({word:'DEMO-phan-hoi-cu',ocr:'DEMO'})}}],tiep:null});
  await doc; assert.doesNotMatch(chu(r),/DEMO-phan-hoi-cu/);
});
test('Rời màn khi cấu hình đang đọc hoặc lưu: không dựng lại hoặc cho ghi tiếp',async()=>{
  for(const k of ['doc','luu']) {
    const cho=tre(), args={[k]:()=>cho.p}, d=await dung(args);
    if(k==='luu')await d.p;
    const form=tim(d.r,'form'); const old=chu(d.r);
    const pending=k==='luu'?form.goi('submit'):d.p;
    d.controller.abort(); assert.equal(d.r.con.length,0);
    cho.xong({cau_hinh:CH,phien_ban_cau_hinh:8}); await pending;
    assert.equal(d.r.con.length,0); await form.goi('submit'); assert.equal(d.calls.length,0);
    assert.ok(old);
  }
});
test('Đọc danh mục lỗi có câu Việt cố định, không lộ chi tiết',async()=>{
  const {r,p}=await dung({tim:async()=>{throw Error('DEMO-chi-tiet-an');}}); await p;
  const panel=panels(r)[1]; tim(panel,'input').value=ID; await tim(panel,'form').goi('submit');
  assert.match(chu(panel),/Chưa đọc được danh mục có quyền/); assert.doesNotMatch(chu(panel),/chi-tiet-an/);
});
