import {hienThi} from '/ui/index.js';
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
