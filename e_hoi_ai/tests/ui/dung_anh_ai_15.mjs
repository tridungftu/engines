// DEMO dùng chính điểm vào/CSS gói. Mọi script và stylesheet đều là tệp ngoài.
import {mkdir,writeFile} from 'node:fs/promises';
export const dich = new URL('../../docs/anh-ai-15/',import.meta.url);
await mkdir(dich,{recursive:true});
await writeFile(new URL('index.html',dich),`<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'none'; img-src 'self'">
<title>DEMO — Màn quản trị Hỏi AI AI-15</title>
<link rel="stylesheet" href="khung.css"><link rel="stylesheet" href="/ui/quan_tri.css">
<script type="module" src="demo.js"></script></head>
<body><p class="demo">DEMO · KttCore giả · 02/12/2026 · Chưa nối Core hoặc máy AI thật</p><main></main></body></html>\n`,'utf8');
await writeFile(new URL('khung.css',dich),`body{margin:0;background:#f4f6fa;padding:22px;font-family:"Segoe UI",sans-serif}.demo{max-width:1100px;margin:0 auto 16px;color:#657a90;font-size:13px}@media(max-width:640px){body{padding:12px}}\n`,'utf8');
await writeFile(new URL('demo.js',dich),`import {hienThi} from '/ui/index.js';
const controller=new AbortController(),signal=controller.signal;
const models=[{id_model:'model-demo',kha_dung:true},{id_model:'model-demo-b',kha_dung:true}];
let phien=7;
const config={local_ai:{url:'http://127.0.0.1:11434',timeout_giay:60},quy_tac_model:[{mau_ma_prompt:'demo.*',uu_tien:'model-demo',du_phong:['model-cu-demo']}]};
globalThis.KttCore={engine(ma,{signal}={}){
 if(ma!=='e_hoi_ai'||!(signal instanceof AbortSignal))throw Error('Sai ngữ cảnh DEMO');
 return {
  cau_hinh:{async doc(){return {cau_hinh:structuredClone(config),phien_ban_cau_hinh:phien};},async luu(gt,rv){if(rv!==phien)throw {status:409};return {phien_ban_cau_hinh:++phien};}},
  ngan:{async tim(bang,loc,trang){if(bang!=='model_phat_hien'||trang.gioi_han!==100)throw Error('Sai chữ ký ngăn');return {danh_sach:models,tiep:null};}},
  dinh_dang:{ngay(x){return new Intl.DateTimeFormat('vi-VN',{day:'2-digit',month:'2-digit',year:'numeric',timeZone:'Asia/Ho_Chi_Minh'}).format(new Date(x));}},
  async thao_tac(ma,gt,{signal}={}){
    if(signal.aborted)throw Error('Đã rời màn');
    const ket_qua=ma==='tim_may_ai'?{danh_sach:[{url:config.local_ai.url,models}],so_da_kiem:2}:
      {url:gt.url,ket_noi:location.hash!=='#loi',models:location.hash==='#loi'?[]:models,kiem_luc:'2026-12-02T04:55:00Z'};
    return {trang_thai:'XONG',ket_qua};
  }
 };
}};
const sdk=globalThis.KttCore.engine('e_hoi_ai',{signal});
const dung=await hienThi(document.querySelector('main'),{sdk,engine:{ma:'e_hoi_ai',ten:'Hỏi AI'},signal,goc_tai_nguyen:'/'});
if(location.hash==='#cloud')document.querySelectorAll('[role=tab]')[1].click();
else {
  [...document.querySelectorAll('button')].find(b=>b.textContent==='Kiểm tra kết nối').click();
  await new Promise(ok=>setTimeout(ok,0));
  if(location.hash!=='#loi'&&!document.body.textContent.includes('không còn trên máy'))throw Error('Thiếu cảnh báo model mất');
}
if(document.documentElement.scrollWidth>innerWidth)throw Error('Màn tràn ngang');
document.body.dataset.kiem='dat';
globalThis.dungDemo=()=>{controller.abort();dung();};
`,'utf8');
console.log('[ĐẠT] Đã dựng HTML/JS/CSS DEMO AI-15, dùng tài nguyên thật của gói.');
