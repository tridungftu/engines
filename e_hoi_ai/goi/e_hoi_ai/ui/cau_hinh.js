// Màn module; mọi dữ liệu qua cổng engine của Core, DOM dùng textContent.
export default async function cauHinh(goc, {sdk:api, signal} = {}) {
  if (signal?.aborted) return;
  const doc = goc.ownerDocument;
  function ec(el, ten, fn) { el.addEventListener(ten, ev => { if (!signal?.aborted) return fn(ev); }, {signal}); }
  function tao(the, chu, cha = goc, lop) {
    const el = doc.createElement(the); if (chu !== undefined) el.textContent = chu;
    if (lop) el.classList.add(lop); cha.appendChild(el); return el;
  }
  function nut(cha, chu, fn) { const el = tao('button', chu, cha); el.type = 'button'; ec(el,'click', fn); return el; }
  function o(cha, ten, goiY, mau, kieu = 'text') {
    const khung = tao('div', undefined, cha), nhan = tao('label', undefined, khung);
    tao('span', ten, nhan);
    const el = tao(kieu === 'select' ? 'select' : 'input', undefined, nhan);
    if (kieu !== 'select') el.type = kieu;
    el.placeholder = mau; el.setAttribute('aria-label', ten);
    tao('small', goiY + (kieu === 'select' ? ` Ví dụ: ${mau}.` : ''), khung);
    const loi = tao('small', '', khung, 'loi-o'); loi.setAttribute('role', 'alert');
    return {el, loi};
  }
  function bao(oNhap, chu = '') { oNhap.loi.textContent = chu; oNhap.el.setAttribute('aria-invalid', chu ? 'true' : 'false'); return !chu; }
  goc.replaceChildren(); goc.classList.add('ktt-may-ai');

  const form = tao('form'); form.noValidate = true;
  const the = tao('section', undefined, form, 'the'), dau = tao('header', undefined, the, 'dau');
  tao('h2', '▤  Máy AI', dau);
  const nhan = tao('span', 'Chưa kiểm tra', dau, 'nhan'); nhan.setAttribute('role', 'status');
  const than = tao('div', undefined, the, 'than'), luoi = tao('div', undefined, than, 'luoi');
  const ip = o(luoi, 'Địa chỉ IP', 'Máy Local AI trong LAN hoặc Tailscale. Dùng IP, không dùng tên miền.', '127.0.0.1');
  const cong = o(luoi, 'Cổng', 'Cổng dịch vụ trên máy AI, từ 1 đến 65535.', '11434', 'number');
  cong.el.min = '1'; cong.el.max = '65535'; cong.el.step = '1';
  const hangNut = tao('div', undefined, than, 'hang-nut');
  const kiem = nut(hangNut, 'Kiểm tra kết nối', () => thaoTac('kiem_ket_noi'));
  const tim = nut(hangNut, 'Tự tìm máy AI', () => thaoTac('tim_may_ai'));
  const moi = nut(hangNut, 'Cập nhật danh sách model', () => thaoTac('lay_danh_sach_model'));
  tao('small', 'Tự tìm trong địa chỉ đã biết và cổng Local thông dụng; tối đa 16 địa chỉ. Máy LAN mới: nhập IP và kiểm tra kết nối.', than);
  const ketQua = tao('p', '', than); ketQua.setAttribute('role', 'status'); ketQua.setAttribute('aria-live', 'polite');
  const cacMay = tao('div', undefined, than);
  tao('h3', 'Model trên máy AI', than);
  const danhSach = tao('ul', undefined, than, 'danh-sach-model'); danhSach.setAttribute('aria-label', 'Danh sách model trên máy');
  tao('h3', 'Quy tắc chọn model', than);
  tao('p', 'Xét từ trên xuống: model ưu tiên, rồi các model dự phòng theo thứ tự. Mẫu * áp dụng cho mọi mã prompt; không có quy tắc phù hợp thì chọn model khả dụng đầu tiên từ máy AI.', than);
  const bang = tao('table', undefined, tao('div', undefined, than, 'bang')), head = tao('tr', undefined, tao('thead', undefined, bang));
  for (const ten of ['Mẫu mã prompt', 'Model ưu tiên', 'Model dự phòng', 'Thứ tự']) tao('th', ten, head).setAttribute('scope', 'col');
  const body = tao('tbody', undefined, bang);
  const them = nut(than, 'Thêm quy tắc', () => { quyTac.push({mau_ma_prompt:'', uu_tien:'', du_phong:[]}); veBang(); });
  const nangCao = tao('details', undefined, than); tao('summary', 'Nâng cao', nangCao);
  const luoiNC = tao('div', undefined, nangCao, 'luoi');
  const timeout = o(luoiNC, 'Thời hạn chờ (giây)', 'Xử lý việc: trên 0 đến 600 giây. Kiểm kết nối: tối đa 2 giây mỗi API.', '60', 'number');
  timeout.el.min = '0.01'; timeout.el.max = '600'; timeout.el.step = 'any';
  const duongDan = o(luoiNC, 'Đường dẫn API', 'Giữ đường dẫn hiện tại khi sửa IP/cổng. Thường để địa chỉ gốc.', '/v1', 'select');
  for (const path of ['', '/', '/v1', '/v1/', '/v1/chat/completions']) tao('option', path || 'Địa chỉ gốc', duongDan.el).value = path;
  const nhanTat = tao('label', undefined, nangCao, 'tat-suy-nghi');
  const tatSuyNghi = tao('input', undefined, nhanTat);
  tatSuyNghi.type = 'checkbox';
  tao('span', 'Tắt suy nghĩ của model', nhanTat);
  tao('small', 'Chỉ áp dụng cho Ollama. Bật để model trả lời thẳng, có thể nhanh hơn khi trích dữ liệu JSON dài.', nangCao);
  const cuoi = tao('div', undefined, than, 'hang-nut'), luu = tao('button', 'Lưu cấu hình', cuoi); luu.type = 'submit';
  const taiLai = nut(cuoi, 'Tải lại cấu hình', () => docLai());
  const thongBao = tao('p', '', than); thongBao.setAttribute('role','status'); thongBao.setAttribute('aria-live','polite');
  let phienBan = null, models = [], quyTac = [], khoa = true, ban = 0, cacO = [], daKiem = false;
  function thongDiep(chu, loi = false) { thongBao.textContent = chu; thongBao.setAttribute('role',loi ? 'alert':'status'); }
  function trangThai(chu, dat = false) { nhan.textContent = chu; nhan.setAttribute('data-dat',String(dat)); }
  function khoaNut(co) { for (const n of [kiem,tim,moi,luu,taiLai,them]) n.disabled = co || (n === luu && khoa); }
  function doiDiaChi() { ban++; models = []; daKiem = false; veBang(); trangThai('Chưa kiểm tra'); ketQua.textContent = 'Địa chỉ đang sửa; kiểm tra lại để cập nhật model.'; cacMay.replaceChildren(); }
  ec(ip.el,'input',doiDiaChi); ec(cong.el,'input',doiDiaChi);
  ec(duongDan.el,'change',doiDiaChi);
  function layUrl() {
    const host = ip.el.value.trim().replace(/^\[|\]$/g,''), port = Number(cong.el.value);
    let hopLe = host === 'localhost'; const v4 = host.split('.').map(Number);
    if (/^\d+\.\d+\.\d+\.\d+$/.test(host) && v4.every((x,i) => x >= 0 && x <= 255 && String(x) === host.split('.')[i])) {
      const [a,b] = v4; hopLe = a === 127 || a === 10 || (a === 172 && b >= 16 && b <= 31) || (a === 192 && b === 168) || (a === 100 && b >= 64 && b <= 127);
    }
    if (host.includes(':')) { try { const h = new URL(`http://[${host}]:1`).hostname.toLowerCase(); hopLe = h === '[::1]' || h.startsWith('[fd7a:115c:a1e0:'); } catch { hopLe = false; } }
    const okIp = bao(ip,hopLe ? '' : 'Nhập IP nội bộ, loopback hoặc Tailscale hợp lệ; không nhập URL hay tên miền.');
    const okCong = bao(cong,cong.el.value.trim() && Number.isInteger(port) && port > 0 && port <= 65535 ? '' : 'Nhập số nguyên từ 1 đến 65535.');
    return okIp && okCong ? `http://${host.includes(':') ? `[${host}]` : host}:${port}${duongDan.el.value}` : null;
  }
  ec(ip.el,'change',layUrl); ec(cong.el,'change',layUrl);
  function chon(cha, ten, gt, doi) {
    const truong = o(cha,ten,'Chọn model từ máy AI; giữ giá trị cũ nếu chưa khả dụng.','model-demo','select');
    tao('option','Chọn model',truong.el).value = '';
    const ids = models.filter(m => m.kha_dung).map(m => m.id_model);
    for (const id of new Set([...ids,...(gt ? [gt] : [])])) {
      const conTrenMay = models.some(m => m.id_model === id);
      const ghiChu = ids.includes(id) ? '' : daKiem && !conTrenMay ? ' (không còn trên máy)' : ' (chưa khả dụng)';
      tao('option',id + ghiChu,truong.el).value = id;
    }
    const ghiChu = tao('small', '', cha, 'canh-bao-model');
    function capNhat() {
      const id = truong.el.value;
      ghiChu.textContent = id && daKiem && !models.some(m => m.id_model === id)
        ? 'Model đã chọn không còn trên máy. Lựa chọn được giữ nguyên; chọn model khác để thay thế.' : '';
    }
    truong.el.value = gt; capNhat();
    ec(truong.el,'change',() => { doi(truong.el.value); capNhat(); bao(truong,truong.el.value ? '' : 'Chọn một model.'); }); return truong;
  }
  function chuyen(ds,i,delta) { const j = i + delta; if (j >= 0 && j < ds.length) { [ds[i],ds[j]] = [ds[j],ds[i]]; veBang(); } }
  function veBang() {
    danhSach.replaceChildren();
    for (const m of models) tao('li', m.id_model + (m.kha_dung ? '' : ' (chưa khả dụng)'), danhSach);
    body.replaceChildren(); cacO = [];
    quyTac.forEach((q,i) => {
      const row = tao('tr',undefined,body), mau = o(tao('td',undefined,row),'Mẫu mã prompt','Ví dụ demo.* hoặc *; phân biệt hoa/thường.','demo.*');
      mau.el.value = q.mau_ma_prompt; ec(mau.el,'input',() => { q.mau_ma_prompt = mau.el.value; bao(mau,q.mau_ma_prompt.trim() ? '' : 'Nhập mẫu mã prompt, ví dụ demo.*.'); });
      const uu = chon(tao('td',undefined,row),'Model ưu tiên',q.uu_tien,v => { q.uu_tien = v; }), du = tao('td',undefined,row), duO = [];
      q.du_phong.forEach((id,j) => {
        const nhom = tao('div',undefined,du); duO.push(chon(nhom,`Dự phòng ${j+1}`,id,v => { q.du_phong[j] = v; }));
        nut(nhom,'Lên',() => chuyen(q.du_phong,j,-1)).disabled = j === 0;
        nut(nhom,'Xuống',() => chuyen(q.du_phong,j,1)).disabled = j === q.du_phong.length-1;
        nut(nhom,'Bỏ model',() => { q.du_phong.splice(j,1); veBang(); });
      });
      nut(du,'Thêm dự phòng',() => { q.du_phong.push(''); veBang(); });
      const tt = tao('td',undefined,row);
      nut(tt,'Lên',() => chuyen(quyTac,i,-1)).disabled = i === 0;
      nut(tt,'Xuống',() => chuyen(quyTac,i,1)).disabled = i === quyTac.length-1;
      nut(tt,'Bỏ quy tắc',() => { quyTac.splice(i,1); veBang(); }); cacO.push({mau,uu,duO});
    });
  }
  function dienUrl(url) { const u = new URL(url); ip.el.value = u.hostname.replace(/^\[|\]$/g,''); cong.el.value = u.port || '80'; duongDan.el.value = u.pathname === '/' && !url.endsWith('/') ? '' : u.pathname; }
  async function thaoTac(ma) {
    if (signal?.aborted) return;
    const url = ma === 'tim_may_ai' ? null : layUrl(); if (ma !== 'tim_may_ai' && !url) return;
    const luc = ban; khoaNut(true); ketQua.textContent = 'Đang kiểm tra…';
    try {
      const tt = await api.thao_tac(ma,url ? {url,timeout_giay:2} : {}, {signal});
      if (signal?.aborted || luc !== ban) return;
      if (tt.trang_thai === 'DANG_CHAY') {
        trangThai('Đang chờ kết quả');
        ketQua.textContent = 'Core đang xử lý thao tác. Chưa có kết quả kiểm; cập nhật lại danh sách sau khi thao tác hoàn tất.';
        return;
      }
      if (tt.trang_thai !== 'XONG' || !tt.ket_qua || typeof tt.ket_qua !== 'object') throw Error('Chưa có kết quả kiểm.');
      const kq = tt.ket_qua;
      if (ma === 'tim_may_ai') {
        cacMay.replaceChildren(); ketQua.textContent = kq.danh_sach.length ? `Tìm thấy ${kq.danh_sach.length} máy AI. Chọn máy để kiểm tra model.` : 'Không tìm thấy máy AI trong các địa chỉ đã biết. Nhập IP và kiểm tra kết nối.';
        for (const may of kq.danh_sach) nut(cacMay,`Chọn ${may.url}`,() => { dienUrl(may.url); doiDiaChi(); });
      } else {
        if (typeof kq.ket_noi !== 'boolean' || !Array.isArray(kq.models)) throw Error('Kết quả kiểm không hợp lệ.');
        models = kq.models; daKiem = kq.ket_noi; veBang(); trangThai(kq.ket_noi ? '✓ Kết nối được' : 'Không kết nối được',kq.ket_noi);
        ketQua.textContent = kq.ket_noi ? (models.some(m => m.kha_dung) ? 'Danh sách model đã cập nhật từ máy AI.' : 'Kết nối được nhưng chưa có model khả dụng. Tải model rồi kiểm tra lại.') : 'Không kết nối được. Kiểm tra IP, cổng và dịch vụ Local AI.';
        if (kq.kiem_luc && Number.isFinite(Date.parse(kq.kiem_luc))) {
          const ngay = api.dinh_dang.ngay(kq.kiem_luc);
          const gio = new Intl.DateTimeFormat('vi-VN',{hour:'2-digit',minute:'2-digit',second:'2-digit',timeZone:'Asia/Ho_Chi_Minh'}).format(new Date(kq.kiem_luc));
          ketQua.textContent += ` Kiểm lúc ${gio} · ${ngay}.`;
        }
      }
    } catch { if (!signal?.aborted && luc === ban) { models = []; daKiem = false; veBang(); trangThai('Không kết nối được'); ketQua.textContent = 'Chưa kiểm được máy AI. Kiểm tra dịch vụ và quyền quản trị rồi thử lại.'; } }
    finally { if (!signal?.aborted) khoaNut(false); }
  }
  ec(form,'submit',async ev => {
    ev.preventDefault(); if (luu.disabled || khoa) return;
    const url = layUrl(), giay = Number(timeout.el.value);
    let dat = bao(timeout,timeout.el.value.trim() && Number.isFinite(giay) && giay > 0 && giay <= 600 ? '' : 'Nhập thời hạn trên 0 đến 600 giây.');
    cacO.forEach((r,i) => {
      dat = bao(r.mau,quyTac[i].mau_ma_prompt.trim() ? '' : `Dòng ${i+1}: nhập mẫu mã prompt.`) && dat;
      dat = bao(r.uu,quyTac[i].uu_tien ? '' : `Dòng ${i+1}: chọn model ưu tiên.`) && dat;
      r.duO.forEach((d,j) => { dat = bao(d,quyTac[i].du_phong[j] ? '' : `Dòng ${i+1}: chọn model dự phòng ${j+1} hoặc bỏ ô.`) && dat; });
    });
    if (!url || !dat) { thongDiep('Chưa lưu. Sửa các ô có thông báo lỗi.',true); return; }
    const giaTri = {local_ai:{url,timeout_giay:giay,tat_suy_nghi:tatSuyNghi.checked},quy_tac_model:quyTac.map(q => ({...q,mau_ma_prompt:q.mau_ma_prompt.trim(),du_phong:[...q.du_phong]}))};
    khoaNut(true); thongDiep('Đang lưu…');
    try { const kq = await api.cau_hinh.luu(giaTri,phienBan); if (signal?.aborted) return; phienBan = kq.phien_ban_cau_hinh; thongDiep('Đã lưu cấu hình.'); }
    catch (loi) {
      if (signal?.aborted) return;
      const cas = loi.ma === 'NGAN_XUNG_DOT' || loi.code === 'NGAN_XUNG_DOT' || loi.status === 409 || loi.ma === 'CAU_HINH_XUNG_DOT';
      if (cas) khoa = true;
      thongDiep(cas ? 'Cấu hình đã được người khác sửa, tải lại trước khi lưu' : 'Không lưu được cấu hình. Kiểm tra các ô nhập và thử lại.',true);
    } finally { if (!signal?.aborted) khoaNut(false); }
  });
  async function docLai() {
    if (signal?.aborted) return;
    const luc = ++ban;
    khoa = true; khoaNut(true); thongDiep('Đang đọc cấu hình…');
    try {
      const kq = await api.cau_hinh.doc(), ch = kq.cau_hinh || {};
      if (signal?.aborted || luc !== ban) return;
      phienBan = kq.phien_ban_cau_hinh; quyTac = structuredClone(ch.quy_tac_model || []);
      if (ch.local_ai?.url) dienUrl(ch.local_ai.url); else { ip.el.value = ''; cong.el.value = '11434'; duongDan.el.value = ''; }
      tatSuyNghi.checked = ch.local_ai?.tat_suy_nghi === true;
      timeout.el.value = String(ch.local_ai?.timeout_giay ?? 60); models = []; daKiem = false;
      if (ch.local_ai?.url) {
        let tiep = null; do {
          const trang = await api.ngan.tim('model_phat_hien',{url:ch.local_ai.url},{gioi_han:100,tiep});
          if (signal?.aborted || luc !== ban) return;
          models.push(...trang.danh_sach.map(b => b.gia_tri ?? b)); tiep = trang.tiep;
        } while (tiep);
      }
      cacMay.replaceChildren(); veBang(); khoa = false; trangThai('Chưa kiểm tra');
      ketQua.textContent = models.length ? 'Model từ lần kiểm trước; kiểm tra kết nối để cập nhật trạng thái hiện tại.' : 'Chưa có kết quả kiểm. Nhập IP và kiểm tra kết nối.'; thongDiep('');
    } catch { if (!signal?.aborted && luc === ban) thongDiep('Chưa đọc được cấu hình hoặc danh sách model. Tải lại cấu hình để thử lại.',true); }
    finally {
      if (!signal?.aborted) {
        if (luc !== ban) thongDiep('Địa chỉ đã thay đổi trong lúc đọc cấu hình. Tải lại cấu hình trước khi lưu.',true);
        khoaNut(false);
      }
    }
  }
  await docLai();
}
