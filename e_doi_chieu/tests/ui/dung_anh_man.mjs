// DEMO chỉ dùng điểm vào và CSS thật của gói; không mạng ngoài.
import {mkdir,writeFile,readFile} from 'node:fs/promises';
export const dich = new URL('../../docs/anh-man/',import.meta.url);
await mkdir(dich,{recursive:true});
const schema=JSON.parse(await readFile(new URL('../../goi/e_doi_chieu/cau_hinh.schema.json',import.meta.url),'utf8'));
await writeFile(new URL('index.html',dich),`<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'none'; img-src 'none'">
<title>DEMO — Quản trị Đối chiếu bản ký MAN</title><link rel="stylesheet" href="khung.css">
<script type="module" src="demo.js"></script></head>
<body><p class="demo">DEMO · Đã kiểm bằng Core giả (CoreGia) · 02/12/2026 · Chưa nối Core thật</p><main></main></body></html>\n`,'utf8');
await writeFile(new URL('khung.css',dich),`body{margin:0;background:#f4f6fa;padding:22px;font:18px "Segoe UI",Arial,sans-serif}main,.demo{max-width:1120px;margin:0 auto}.demo{margin-bottom:16px;color:#61758b;font-size:13px}@media(max-width:640px){body{padding:12px;font-size:16px}}\n`,'utf8');
await writeFile(new URL('demo.js',dich),`import {hienThi} from '/ui/index.js';
const CH=${JSON.stringify(schema.examples[0])};
const controller=new AbortController(),signal=controller.signal;
let rv=7;
globalThis.KttCore={engine(ma,{phap_nhan_id,signal}={}){
 if(ma!=='e_doi_chieu'||!(signal instanceof AbortSignal))throw Error('Sai ngữ cảnh DEMO');
 return {cau_hinh:{async doc(){return {cau_hinh:structuredClone(CH),phien_ban_cau_hinh:rv};},
 async luu(v,ver){if(location.hash==='#cas'||ver!==rv)throw {status:409};return {phien_ban_cau_hinh:++rv};}},
 ngan:{async tim(bang,loc,trang){
 if(phap_nhan_id!=='00000000-0000-0000-0000-000000000001'||bang!=='loi_ocr_de_xuat'||Object.keys(loc).length||trang.gioi_han!==100)throw Error('Sai ngăn DEMO');
 return {danh_sach:[{gia_tri:{noi_dung:JSON.stringify({ocr:'hơp',word:'hợp',lan_gap:[{},{}],trang_thai:'cho_duyet'})}}],tiep:null};}}};
}};
const sdk=KttCore.engine('e_doi_chieu',{signal});
const dung=await hienThi(document.querySelector('main'),{sdk,engine:{ma:'e_doi_chieu'},signal,goc_tai_nguyen:'/'});
globalThis.dungDemo=()=>{controller.abort();dung();};
if(location.hash==='#ocr'){
 document.querySelectorAll('[role=tab]')[1].click();
 const panel=document.querySelectorAll('[role=tabpanel]')[1];
 panel.querySelector('input').value='00000000-0000-0000-0000-000000000001';
 panel.querySelector('form').dispatchEvent(new Event('submit',{cancelable:true}));
 await new Promise(r=>setTimeout(r,50));
 if(!panel.textContent.includes('Đã đọc danh mục.'))throw Error('Chưa đọc danh mục DEMO');
}
if(location.hash==='#cas'){
 document.querySelector('form').dispatchEvent(new Event('submit',{cancelable:true}));
 await new Promise(r=>setTimeout(r,50));
 if(!document.querySelector('main').textContent.includes('người khác sửa'))throw Error('Thiếu thông báo CAS');
}
if(location.hash==='#nang-cao')document.querySelector('details').open=true;
await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
document.body.dataset.kiem='dat';
`,'utf8');
