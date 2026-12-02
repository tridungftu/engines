import {hienThi} from '/ui/index.js';
const CH={"phien_ban_cau_hinh":"DEMO-1","ma_bo_chuan_hoa":"DEMO-chuan-hoa","bam_bo_chuan_hoa":"sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","ma_tu_dien":"DEMO-tu-dien","bam_tu_dien":"sha256:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb","phuong_phap_detector":"DEMO-phat-hien","phien_ban_detector":"DEMO-1","thoi_han_chiem_luot_giay":180,"nguong_ocr_kem":null,"so_trang_toi_da":60,"ky_tu_moi_tai_lieu":500000,"ky_tu_hai_tai_lieu":1000000,"diem_lech_toi_da":10000,"ho_so_mib":20,"tep_mib":20,"pixel_anh":20000000,"tong_byte_tep_con":134217728,"docx_giai_nen_mib":100,"docx_so_muc":2000,"hoc_loi_ocr":{"so_lan":3,"phien_ban":"DEMO-1","nguon_do":"DEMO-do-gia","ma_phe_duyet":"DEMO-duyet-gia"}};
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
