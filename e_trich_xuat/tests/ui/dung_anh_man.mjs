// Trang QA DEMO dùng điểm vào/CSS thật; script và stylesheet đều ở tệp ngoài.
import {mkdir,writeFile} from 'node:fs/promises';
export const dich = new URL('../../docs/anh-man/',import.meta.url);
await mkdir(dich,{recursive:true});
await writeFile(new URL('index.html',dich),`<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'none'; img-src 'self'">
<title>DEMO — Quản trị trích xuất MAN</title>
<link rel="stylesheet" href="khung.css"><link rel="stylesheet" href="/ui/quan_tri.css">
<script type="module" src="demo.js"></script></head>
<body><p class="demo">DEMO · KttCore giả · 02/12/2026 · Chưa nối Core thật</p><main></main></body></html>\n`,'utf8');
await writeFile(new URL('khung.css',dich),`body{margin:0;background:#f4f6fa;padding:22px;font-family:"Segoe UI",sans-serif}.demo{max-width:1018px;margin:0 auto 16px;color:#657a90;font-size:13px}main{max-width:1018px;margin:auto}@media(max-width:640px){body{padding:12px}}\n`,'utf8');
await writeFile(new URL('demo.js',dich),`import {hienThi} from '/ui/index.js';
const controller=new AbortController(),signal=controller.signal;
let phien=7, giaTri={ngan_sach_token_vao_toi_da:24000}, daDoc=0, daLuu=0;
globalThis.KttCore={engine(ma,{signal}={}){
 if(ma!=='e_trich_xuat'||!(signal instanceof AbortSignal))throw Error('Sai ngữ cảnh DEMO');
 return {cau_hinh:{
  async doc(){daDoc++; if(location.hash==='#loi-doc')throw Error('DEMO_KHONG_HIEN');return {cau_hinh:location.hash==='#chua-cau-hinh'?{}:{...giaTri},phien_ban_cau_hinh:phien};},
  async luu(gt,pv){daLuu++;if(location.hash==='#xung-dot'||pv!==phien)throw {status:409};giaTri={...gt};return {phien_ban_cau_hinh:++phien};}
 }};
}};
const dung=await hienThi(document.querySelector('main'),{engine:{ma:'e_trich_xuat',ten:'Trích thông tin hợp đồng'},signal,goc_tai_nguyen:'/'});
if(daDoc!==1||daLuu!==0)throw Error('Màn tự lưu khi đọc.');
if(location.hash==='#xung-dot') {
 document.querySelector('button[type=submit]').click();
 await new Promise(ok=>setTimeout(ok,0));
 if(!document.querySelector('button[type=submit]').disabled||!document.body.textContent.includes('người khác sửa'))throw Error('Thiếu khóa CAS.');
}
if(document.documentElement.scrollWidth>innerWidth)throw Error('Màn tràn ngang.');
document.body.dataset.kiem='dat';
globalThis.dungDemo=()=>{controller.abort();dung();};
`,'utf8');
console.log('[ĐẠT] Đã dựng trang DEMO MAN dùng tài nguyên thật của gói.');
