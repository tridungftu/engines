import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import test from 'node:test';
import {DEMO,taoCore,taoGoc,tatCa,chu,tim,nhap} from './core_gia.mjs';
const nguon=await readFile(new URL('../../goi/e_hoi_ai/ui/cau_hinh.js',import.meta.url),'utf8');
const {hienThi:nap}=await import('../../goi/e_hoi_ai/ui/index.js');
async function dung(opts) {
  const ctx=taoCore(opts),gocMan=taoGoc(),controller=new AbortController();
  const dung=await nap(gocMan,{sdk:ctx.core.engine('e_hoi_ai',{signal:controller.signal}),engine:{ma:'e_hoi_ai'},signal:controller.signal});
  const goc=tatCa(gocMan).find(n=>n.thuocTinh.role==='tabpanel');
  return {goc,gocMan,dung,controller,...ctx};
}
async function bam(goc,ten) { await tim(goc,'button',ten).goi('click'); }
async function sua(goc,ten,gt) { const el=nhap(goc,ten);el.value=gt;await el.goi(el.the==='select'?'change':'input'); }
async function luu(goc) { await tim(goc,'form').goi('submit'); }

test('Đọc phân trang, tách IP/cổng, lưu và tăng CAS; giữ thứ tự dự phòng',async()=>{
  const {goc,daLuu,daTim}=await dung();assert.equal(daTim.length,2);assert.deepEqual(daTim[0].loc,{url:DEMO.local_ai.url});
  assert.equal(nhap(goc,'Địa chỉ IP').value,'127.0.0.1');assert.equal(nhap(goc,'Cổng').value,'11434');
  assert.match(chu(goc),/Máy AI/);assert.match(chu(goc),/lần kiểm trước/);
  await sua(goc,'Cổng','1234');await sua(goc,'Thời hạn chờ (giây)','25');await luu(goc);
  assert.deepEqual(daLuu[0],{giaTri:{...DEMO,local_ai:{url:'http://127.0.0.1:1234',timeout_giay:25,tat_suy_nghi:false}},rv:7});
  await luu(goc);assert.equal(daLuu[1].rv,8);assert.match(chu(goc),/Đã lưu cấu hình/);
});
test('CAS xung đột giữ dữ liệu và khóa lưu đến khi tải lại',async()=>{
  const {goc,daLuu,trangThai}=await dung({xungDot:true});await sua(goc,'Thời hạn chờ (giây)','30');await luu(goc);
  assert.match(chu(goc),/Cấu hình đã được người khác sửa, tải lại trước khi lưu/);
  assert.equal(nhap(goc,'Thời hạn chờ (giây)').value,'30');await luu(goc);assert.equal(daLuu.length,1);
  trangThai.xungDot=false;trangThai.phien=9;await bam(goc,'Tải lại cấu hình');await luu(goc);assert.equal(daLuu[1].rv,9);
});
for (const [ten,gt,loi] of [['Địa chỉ IP','8.8.8.8',/Nhập IP nội bộ/],['Địa chỉ IP','127.0.0.01',/Nhập IP nội bộ/],['Địa chỉ IP','ai.example',/Nhập IP nội bộ/],['Địa chỉ IP','http://127.0.0.1:1234',/Nhập IP nội bộ/],['Cổng','65536',/Nhập số nguyên/],['Cổng','1.5',/Nhập số nguyên/],['Cổng','',/Nhập số nguyên/],['Thời hạn chờ (giây)','0',/Nhập thời hạn/],['Thời hạn chờ (giây)','601',/Nhập thời hạn/]]) {
  test(`Lỗi cạnh ô ${ten}: ${gt}`,async()=>{const {goc,daLuu}=await dung();await sua(goc,ten,gt);await luu(goc);assert.equal(daLuu.length,0);assert.match(chu(goc),loi);assert.equal(nhap(goc,ten).thuocTinh['aria-invalid'],'true');});
}
test('Tạo cấu hình từ trống, thêm/bỏ quy tắc và lỗi nhập tại dòng',async()=>{
  const {goc,daLuu}=await dung({trong:true});await sua(goc,'Địa chỉ IP','127.0.0.1');
  await bam(goc,'Thêm quy tắc');await luu(goc);assert.equal(daLuu.length,0);assert.match(chu(goc),/Dòng 1: nhập mẫu mã prompt/);
  await bam(goc,'Kiểm tra kết nối');await sua(goc,'Mẫu mã prompt','*');await sua(goc,'Model ưu tiên','model-demo');
  await bam(goc,'Thêm dự phòng');await luu(goc);assert.match(chu(goc),/chọn model dự phòng 1 hoặc bỏ ô/);
  await sua(goc,'Dự phòng 1','model-demo-b');await luu(goc);assert.deepEqual(daLuu[0].giaTri.quy_tac_model,[{mau_ma_prompt:'*',uu_tien:'model-demo',du_phong:['model-demo-b']}]);
  await bam(goc,'Bỏ quy tắc');await luu(goc);assert.deepEqual(daLuu[1].giaTri.quy_tac_model,[]);
});
test('Đổi thứ tự quy tắc/dự phòng giữ đúng ý nghĩa runtime',async()=>{
  const cauHinh=structuredClone(DEMO);cauHinh.quy_tac_model.push({mau_ma_prompt:'*',uu_tien:'model-demo-b',du_phong:['model-demo-b','model-demo']});
  const {goc,daLuu}=await dung({cauHinh});let rows=tim(goc,'tbody').con;
  await tim(rows[1].con[3],'button','Lên').goi('click');rows=tim(goc,'tbody').con;
  await tatCa(rows[0].con[2]).filter(n=>n.the==='button'&&n.textContent==='Lên')[1].goi('click');
  await luu(goc);assert.equal(daLuu[0].giaTri.quy_tac_model[0].mau_ma_prompt,'*');assert.deepEqual(daLuu[0].giaTri.quy_tac_model[0].du_phong,['model-demo','model-demo-b']);
});
for (const ten of ['Kiểm tra kết nối','Cập nhật danh sách model']) {
  test(`${ten}: thành công, thất bại, model rỗng và lỗi Core`,async()=>{
    const {goc,daGoi,trangThai}=await dung();await bam(goc,ten);
    assert.match(chu(goc),/✓ Kết nối được/);assert.match(chu(goc),/21\/11\/2026/);assert.equal(daGoi[0].gt.url,DEMO.local_ai.url);
    trangThai.models=[];await bam(goc,ten);assert.match(chu(goc),/chưa có model khả dụng/);
    trangThai.matKetNoi=true;await bam(goc,ten);assert.match(chu(goc),/Không kết nối được/);
    trangThai.loiKiem=true;await bam(goc,ten);assert.match(chu(goc),/Chưa kiểm được máy AI/);assert.doesNotMatch(chu(goc),/DEMO-CHI-TIET/);
  });
}
test('Tự tìm: chọn máy, không tìm được, Core lỗi',async()=>{
  const {goc,daGoi,trangThai}=await dung();await bam(goc,'Tự tìm máy AI');assert.match(chu(goc),/Tìm thấy 1 máy/);
  assert.deepEqual(daGoi[0],{ma:'tim_may_ai',gt:{}});await bam(goc,'Chọn http://127.0.0.1:1234');assert.equal(nhap(goc,'Cổng').value,'1234');assert.match(chu(goc),/Chưa kiểm tra/);
  trangThai.khongMay=true;await bam(goc,'Tự tìm máy AI');assert.match(chu(goc),/Không tìm thấy máy AI/);
  trangThai.loiKiem=true;await bam(goc,'Tự tìm máy AI');assert.match(chu(goc),/Chưa kiểm được máy AI/);
});
test('Phản hồi kiểm máy cũ không ghi đè khi địa chỉ đang sửa',async()=>{
  let xong;const cho=new Promise(r=>{xong=r;});const {goc}=await dung({cho});
  const pending=bam(goc,'Kiểm tra kết nối');await sua(goc,'Cổng','1234');xong();await pending;
  assert.doesNotMatch(chu(goc),/✓ Kết nối được/);assert.match(chu(goc),/Địa chỉ đang sửa/);
});
for (const opts of [{loiDoc:true},{loiNgan:true}]) test('Lỗi đọc chặn lưu đè và có nút tải lại',async()=>{
  const {goc,daLuu,trangThai}=await dung(opts);await luu(goc);assert.equal(daLuu.length,0);assert.match(chu(goc),/Chưa đọc được cấu hình/);
  trangThai.loiDoc=false;trangThai.loiNgan=false;await bam(goc,'Tải lại cấu hình');await luu(goc);assert.equal(daLuu.length,1);
});
test('Lỗi lưu chung được ẩn chi tiết, vẫn thử lại được',async()=>{
  const {goc,daLuu,trangThai}=await dung({loiLuu:true});await luu(goc);assert.match(chu(goc),/Không lưu được cấu hình/);assert.doesNotMatch(chu(goc),/DEMO-CHI-TIET/);
  trangThai.loiLuu=false;await luu(goc);assert.equal(daLuu.length,2);
});
for (const url of ['http://[::1]:1234/v1','http://127.0.0.1:1234/v1/chat/completions','http://127.0.0.1:80']) test(`Lưu giữ đường dẫn/IPv6: ${url}`,async()=>{
  const cauHinh={...DEMO,local_ai:{url,timeout_giay:60}};const {goc,daLuu}=await dung({cauHinh});await luu(goc);assert.equal(daLuu[0].giaTri.local_ai.url,url);
});
test('Model không khả dụng giữ giá trị cũ; mã HTML không thành DOM; không có bí mật ở lát này',async()=>{
  const {goc}=await dung({models:[{id_model:'<img src=x onerror=alert(1)>',kha_dung:true},{id_model:'remote-demo',kha_dung:false}]});
  await bam(goc,'Cập nhật danh sách model');assert.match(chu(goc),/không còn trên máy/);assert.equal(tatCa(goc).filter(n=>n.the==='img').length,0);
  assert.equal(tatCa(goc).filter(n=>n.type==='password').length,0);assert.doesNotMatch(chu(goc),/DEMO-CHI-TIET/);
  assert.doesNotMatch(nguon,/innerHTML|\beval\s*\(|\bfetch\s*\(|XMLHttpRequest|localStorage|sessionStorage|\.bi_mat/);
});

test('Hai thẻ dùng điểm vào Core; đổi thẻ giữ bản nháp và thao tác bàn phím',async()=>{
  const {goc,gocMan,dung:don,daGoi}=await dung();
  const tabs=tatCa(gocMan).filter(n=>n.thuocTinh.role==='tab');
  const panels=tatCa(gocMan).filter(n=>n.thuocTinh.role==='tabpanel');
  assert.deepEqual(tabs.map(t=>t.textContent),['Máy AI','Cloud AI']);
  await sua(goc,'Cổng','1234');await tabs[1].goi('click');assert.equal(panels[1].hidden,false);
  assert.match(chu(panels[1]),/Tạm khóa/);assert.equal(nhap(panels[1],'API key Anthropic').disabled,true);
  await tabs[1].goi('keydown',{key:'ArrowLeft'});assert.equal(panels[0].hidden,false);
  assert.equal(nhap(goc,'Cổng').value,'1234');assert.equal(gocMan.ownerDocument.activeElement,tabs[0]);
  don();assert.equal(gocMan.con.length,0);await bam(goc,'Kiểm tra kết nối');assert.equal(daGoi.length,0);
});
test('Model mất giữ nguyên ưu tiên/dự phòng, không tự đổi khi lưu',async()=>{
  const {goc,daLuu}=await dung({models:[{id_model:'model-moi-demo',kha_dung:true}]});
  await bam(goc,'Cập nhật danh sách model');assert.match(chu(goc),/model-demo \(không còn trên máy\)/);
  assert.equal(nhap(goc,'Model ưu tiên').value,'model-demo');assert.equal(nhap(goc,'Dự phòng 1').value,'model-demo-b');
  await luu(goc);assert.deepEqual(daLuu[0].giaTri.quy_tac_model,DEMO.quy_tac_model);
  assert.match(chu(nhap(goc,'Danh sách model trên máy')),/model-moi-demo/);
});
for (const trang_thai of ['DANG_CHAY','LOI']) test(`Phong bì ${trang_thai} không báo kết nối thành công`,async()=>{
  const {goc}=await dung({phongBi:{trang_thai,loi:{thong_diep:'DEMO-CHI-TIET-KHONG-HIEN'},viec_id:'DEMO'}});
  await bam(goc,'Kiểm tra kết nối');assert.doesNotMatch(chu(goc),/✓ Kết nối được|DEMO-CHI-TIET/);
  assert.match(chu(goc),trang_thai==='DANG_CHAY'?/Đang chờ kết quả/:/Chưa kiểm được máy AI/);
});
test('Rời màn hủy signal thao tác, phản hồi muộn không sửa DOM',async()=>{
  let xong;const cho=new Promise(r=>{xong=r;});const {goc,gocMan,controller,trangThai}=await dung({cho});
  const pending=bam(goc,'Kiểm tra kết nối');controller.abort();assert.equal(gocMan.con.length,0);
  const truoc=chu(goc);xong();await pending;assert.equal(chu(goc),truoc);assert.equal(trangThai.daHuy,true);
});
test('Điểm vào dùng KttCore.engine đúng mã và signal khi không có sdk được cấp',async()=>{
  const ctx=taoCore(),goc=taoGoc(),controller=new AbortController();let tinHieu;
  globalThis.KttCore={engine(ma,opts){assert.equal(ma,'e_hoi_ai');tinHieu=opts.signal;return ctx.core.engine(ma,opts);}};
  try { const dung=await nap(goc,{signal:controller.signal});dung();assert.equal(tinHieu.aborted,true); }
  finally { delete globalThis.KttCore; }
});
test('Sửa địa chỉ lúc đang đọc không làm kẹt nút tải lại hoặc ghi đè bản nháp',async()=>{
  let xong;const choDoc=new Promise(r=>{xong=r;}),ctx=taoCore({choDoc}),gocMan=taoGoc();
  const controller=new AbortController();
  const pending=nap(gocMan,{sdk:ctx.core.engine('e_hoi_ai'),signal:controller.signal});
  const goc=tatCa(gocMan).find(n=>n.thuocTinh.role==='tabpanel');
  await sua(goc,'Địa chỉ IP','127.0.0.2');xong();await pending;
  assert.equal(nhap(goc,'Địa chỉ IP').value,'127.0.0.2');
  assert.equal(tim(goc,'button','Lưu cấu hình').disabled,true);
  assert.equal(tim(goc,'button','Tải lại cấu hình').disabled,false);
  assert.match(chu(goc),/Địa chỉ đã thay đổi trong lúc đọc cấu hình/);
  await bam(goc,'Tải lại cấu hình');assert.equal(nhap(goc,'Địa chỉ IP').value,'127.0.0.1');
  assert.equal(tim(goc,'button','Lưu cấu hình').disabled,false);
});
test('Hủy trong lần đọc đầu tiên không dựng lại màn từ phản hồi muộn',async()=>{
  let xong;const choDoc=new Promise(r=>{xong=r;}),ctx=taoCore({choDoc}),goc=taoGoc();
  const controller=new AbortController();
  const pending=nap(goc,{sdk:ctx.core.engine('e_hoi_ai'),signal:controller.signal});
  controller.abort();xong();const don=await pending;don();assert.equal(goc.con.length,0);
});

test('Tắt suy nghĩ của model mặc định bỏ chọn, lưu và đọc lại được',async()=>{
  const o = goc => tatCa(goc).find(n => n.type === 'checkbox');
  const {goc,daLuu} = await dung();
  assert.match(chu(goc), /Tắt suy nghĩ của model/);
  assert.equal(o(goc).checked,false);
  o(goc).checked = true;
  await luu(goc);
  assert.equal(daLuu[0].giaTri.local_ai.tat_suy_nghi,true);
  const moi = await dung({cauHinh:daLuu[0].giaTri});
  assert.equal(o(moi.goc).checked,true);
  o(moi.goc).checked = false;
  await luu(moi.goc);
  assert.equal(moi.daLuu[0].giaTri.local_ai.tat_suy_nghi,false);
});
