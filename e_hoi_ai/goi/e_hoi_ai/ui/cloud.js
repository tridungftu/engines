// Cổng Cloud bản 1: không có đường bật/gọi Cloud; két chỉ trao đổi với Core.
export default async function congCloud(goc, {sdk:api, signal} = {}) {
  if (signal?.aborted) return;
  const doc = goc.ownerDocument;
  function ec(el, ten, fn) { el.addEventListener(ten, ev => { if (!signal?.aborted) return fn(ev); }, {signal}); }
  function tao(the, chu, cha = goc, lop) {
    const el = doc.createElement(the);
    if (chu !== undefined) el.textContent = chu;
    if (lop) el.classList.add(lop);
    cha.appendChild(el); return el;
  }
  function nut(cha, chu, fn) {
    const el = tao('button', chu, cha); el.type = 'button';
    if (fn) ec(el,'click', fn); return el;
  }
  function o(cha, ten, huongDan, mau, kieu = 'text') {
    const khung = tao('div', undefined, cha), nhan = tao('label', undefined, khung);
    tao('span', ten, nhan);
    const el = tao(kieu === 'select' ? 'select' : 'input', undefined, nhan);
    if (kieu !== 'select') el.type = kieu;
    el.setAttribute('aria-label', ten); el.placeholder = mau;
    tao('small', huongDan, khung);
    return el;
  }
  goc.replaceChildren(); goc.classList.add('ktt-cloud-ai');

  const the = tao('section', undefined, goc, 'the'), dau = tao('header', undefined, the, 'dau');
  tao('h2', '☁  Cổng Cloud AI', dau);
  const trangThai = tao('span', undefined, dau, 'trang-thai');
  const congTac = tao('span', undefined, trangThai, 'cong-tac');
  congTac.setAttribute('role', 'switch'); congTac.setAttribute('aria-checked', 'false');
  congTac.setAttribute('aria-disabled', 'true'); congTac.setAttribute('aria-label', 'Bật Cloud AI');
  tao('span', 'Tạm khóa', trangThai);
  const than = tao('div', undefined, the, 'than'), canhBao = tao('div', undefined, than, 'canh-bao');
  tao('strong', 'Tạm khóa — chờ nối qua Mask và két bí mật của Core.', canhBao);
  tao('p', 'Bản 1 chỉ dùng Local AI. Kiểm tra chéo Cloud chưa áp dụng; Local AI chạy bình thường.', canhBao);
  tao('p', 'Chỉ nội dung đã qua Mask mới được gửi Cloud khi bản sau được phê duyệt. Mặc định tắt theo module; M9 và nhóm 07-Nhân sự luôn chỉ Local.', than);
  const luoi = tao('div', undefined, than, 'luoi');
  const nhaCungCap = o(luoi, 'Nhà cung cấp', 'Dự kiến Anthropic (Claude); chưa áp dụng ở bản 1.', 'Anthropic (Claude)', 'select');
  tao('option', 'Anthropic (Claude)', nhaCungCap).value = 'anthropic'; nhaCungCap.disabled = true;
  const model = o(luoi, 'Model', 'Chọn model sau khi mở cổng Cloud. Chưa cấu hình model mặc định.', 'Ví dụ: model-cloud-demo'); model.disabled = true;
  const form = tao('form', undefined, than); form.noValidate = true;
  const key = o(form, 'API key Anthropic', 'Lưu vào két Core; không lưu trong cấu hình engine. Sau khi lưu chỉ hiện 4 ký tự cuối.', 'Nhập key mới để thay thế', 'password');
  key.autocomplete = 'new-password'; key.spellcheck = false; key.maxLength = 4096; key.disabled = true;
  signal?.addEventListener('abort', () => { key.value = ''; }, {once:true});
  const loiKey = tao('small', '', form); loiKey.setAttribute('role', 'alert');
  const meta = tao('small', 'Chưa đọc trạng thái key.', form); meta.setAttribute('role', 'status');
  const hang = tao('div', undefined, form, 'hang-nut');
  const luu = tao('button', 'Lưu key', hang); luu.type = 'submit';
  const xoa = nut(hang, 'Xóa key', () => ghiKey(true));
  const taiLai = nut(hang, 'Tải lại trạng thái key', docKey);
  const thongBao = tao('p', '', form); thongBao.setAttribute('role', 'status'); thongBao.setAttribute('aria-live', 'polite');
  tao('small', 'Lưu hoặc xóa key chỉ thay đổi két bí mật; Cloud vẫn tạm khóa.', form);
  const cuoi = tao('div', undefined, than, 'luoi');
  const tyLe = o(cuoi, 'Tỷ lệ kiểm ngẫu nhiên (%)', 'Bản 1 tắt Cloud. Chính sách 20% → 10% → 5% chỉ áp dụng khi mở bản sau.', '0', 'number');
  tyLe.value = '0'; tyLe.disabled = true;
  const nhomKiem = tao('div', undefined, cuoi);
  nut(nhomKiem, 'Kiểm tra kết nối Cloud').disabled = true;
  tao('small', 'Tạm khóa; không gửi yêu cầu tới nhà cung cấp.', nhomKiem);
  tao('h3', 'Nhật ký gửi ra ngoài', than);
  tao('p', 'Bản 1 không có đường gọi Cloud. Chưa có cửa đọc nhật ký gửi ra ngoài từ Core; chưa thể xác minh lịch sử gửi.', than);
  nut(than, 'Xem nhật ký gửi ra ngoài').disabled = true;
  const nangCao = tao('details', undefined, than); tao('summary', 'Nâng cao', nangCao);
  tao('small', 'Tên bí mật dự kiến: khoa_api_anthropic. Cổng két và nhật ký chờ Core hỗ trợ. Không có bí mật trong cấu hình Local AI.', nangCao);
  let phienBan = null, daLuu = false, khoa = true, dangCho = false;
  function bao(chu, loi = false) { thongBao.textContent = chu; thongBao.setAttribute('role', loi ? 'alert' : 'status'); }
  function nutTrangThai() {
    key.disabled = khoa || dangCho; luu.disabled = khoa || dangCho;
    xoa.disabled = khoa || dangCho || !daLuu; taiLai.disabled = dangCho;
  }
  // Chỉ chấp nhận metadata đúng hợp đồng; không đưa phản hồi thô lên DOM.
  function nhanMeta(kq) {
    if (!kq || typeof kq.da_luu !== 'boolean' || !Number.isSafeInteger(kq.phien_ban) || kq.phien_ban < 0 ||
        (kq.da_luu && (typeof kq.bon_ky_tu_cuoi !== 'string' || [...kq.bon_ky_tu_cuoi].length !== 4))) throw Error('Metadata không hợp lệ');
    phienBan = kq.phien_ban; daLuu = kq.da_luu;
    meta.textContent = daLuu ? `Đã lưu · •••• ${kq.bon_ky_tu_cuoi}` : 'Chưa lưu key.';
  }
  async function docKey() {
    if (signal?.aborted || dangCho) return;
    khoa = true; dangCho = true; key.value = ''; loiKey.textContent = ''; nutTrangThai();
    bao('Đang đọc trạng thái key…'); meta.textContent = 'Chưa đọc trạng thái key.';
    try {
      const kq = await api.bi_mat.trang_thai('khoa_api_anthropic');
      if (signal?.aborted) return;
      nhanMeta(kq);
      khoa = false; bao('');
    } catch { if (!signal?.aborted) bao('Chưa đọc được két bí mật. Kiểm tra quyền và hỗ trợ của Core rồi tải lại trạng thái key.', true); }
    finally { dangCho = false; if (!signal?.aborted) nutTrangThai(); }
  }
  ec(key,'input', () => { loiKey.textContent = ''; key.setAttribute('aria-invalid', 'false'); });
  async function ghiKey(laXoa) {
    if (signal?.aborted || khoa || dangCho || (laXoa && !daLuu)) return;
    let giaTri = key.value;
    if (!laXoa && (giaTri.length < 8 || giaTri.length > 4096 || /\s/.test(giaTri))) {
      loiKey.textContent = 'API key: nhập từ 8 đến 4096 ký tự, không có khoảng trắng.';
      key.setAttribute('aria-invalid', 'true'); key.value = ''; return;
    }
    key.value = ''; loiKey.textContent = ''; dangCho = true; nutTrangThai(); bao('Đang cập nhật két bí mật…');
    try {
      const kq = laXoa ? await api.bi_mat.xoa('khoa_api_anthropic', phienBan) : await api.bi_mat.luu('khoa_api_anthropic', giaTri, phienBan);
      if (signal?.aborted) return;
      if (!kq || kq.da_luu !== !laXoa || !(kq.phien_ban > phienBan)) throw Error('Chưa xác nhận thay đổi két');
      nhanMeta(kq); bao(laXoa ? 'Đã xóa key. Cloud vẫn tạm khóa.' : 'Đã lưu key trong két Core. Cloud vẫn tạm khóa.');
    } catch (loi) {
      if (signal?.aborted) return;
      // Kể cả mất phản hồi cũng phải đọc lại trước lần ghi kế tiếp.
      khoa = true; meta.textContent = 'Cần tải lại để xác nhận trạng thái key.';
      const cas = loi?.status === 409 || ['BI_MAT_XUNG_DOT', 'NGAN_XUNG_DOT'].includes(loi?.ma || loi?.code);
      bao(cas ? 'Key đã được người khác sửa, tải lại trạng thái trước khi lưu hoặc xóa.' : 'Chưa xác nhận được cập nhật key. Tải lại trạng thái trước khi thử lại.', true);
    } finally { giaTri = ''; dangCho = false; if (!signal?.aborted) nutTrangThai(); }
  }
  ec(form,'submit', async ev => { ev.preventDefault(); await ghiKey(false); });
  await docKey();
}
