import {hienThi} from '/ui/index.js';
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
