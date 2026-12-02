// Màn quản trị: chỉ dùng cổng Core; phiên bản CAS được giữ trong bộ nhớ.
export async function nap({ goc, sdk, signal, KttCore = globalThis.KttCore }) {
  if (signal?.aborted) return () => {};
  const doc = goc.ownerDocument;
  const cong = (sdk ?? KttCore.engine("e_trich_xuat", {signal})).cau_hinh;
  let phienBan = null;
  let daDong = false;
  let khoaLuu = true;
  const tao = (ten, chu) => {
    const el = doc.createElement(ten);
    if (chu !== undefined) el.textContent = chu;
    return el;
  };
  const form = tao("form");
  const nhan = tao("label", "Trần ngân sách đầu vào AI (token ước lượng)");
  const o = tao("input");
  o.type = "number";
  o.min = "1024";
  o.max = "100000";
  o.step = "1";
  o.required = true;
  o.value = "16000";
  o.id = "trich-ngan-sach";
  nhan.htmlFor = o.id;
  const luu = tao("button", "Lưu");
  luu.type = "submit";
  luu.disabled = true;
  const taiLai = tao("button", "Tải lại cấu hình");
  taiLai.type = "button";
  const bao = tao("p");
  bao.setAttribute("role", "status");
  bao.setAttribute("aria-live", "polite");
  const huongDan = tao("p", "Giới hạn lượng nội dung gửi vào AI cho mỗi lần xử lý. Mặc định: 16.000 token; cho phép từ 1.024 đến 100.000 token.");
  const tieuDe = tao("h2", "▤  Ngân sách trích xuất");
  const trangThai = tao("span", "Cấu hình engine");
  taiLai.className = "tx-tai-lai";
  form.className = "tx-card";
  huongDan.className = "tx-guide";
  bao.className = "tx-status";
  o.setAttribute("aria-describedby", "tx-huong-dan tx-thong-bao");
  huongDan.id = "tx-huong-dan";
  bao.id = "tx-thong-bao";
  form.append(nhan, o, luu, bao, huongDan, tieuDe, trangThai, taiLai);
  goc.replaceChildren(form);

  const khiLuu = async (suKien) => {
    suKien.preventDefault();
    if (luu.disabled || daDong || khoaLuu) return;
    const n = Number(o.value);
    if (!/^\d+$/.test(o.value) || !Number.isInteger(n) || n < 1024 || n > 100000) {
      bao.textContent = "Nhập số nguyên từ 1.024 đến 100.000 token.";
      return;
    }
    luu.disabled = true;
    taiLai.disabled = true;
    try {
      const kq = await cong.luu({ ngan_sach_token_vao_toi_da: n }, phienBan);
      if (daDong) return;
      if (kq?.phien_ban_cau_hinh == null) throw new Error();
      phienBan = kq.phien_ban_cau_hinh;
      bao.textContent = "Đã lưu cấu hình.";
    } catch (loi) {
      if (daDong) return;
      const ma = loi?.ma ?? loi?.code;
      const xungDot = ma === "NGAN_XUNG_DOT" || ma === "CAU_HINH_XUNG_DOT"
        || loi?.status === 409 || loi?.http_status === 409;
      if (xungDot) khoaLuu = true;
      bao.textContent = xungDot
        ? "Cấu hình đã được người khác sửa, tải lại trước khi lưu."
        : "Không lưu được cấu hình. Hãy thử lại.";
    } finally {
      if (!daDong) { luu.disabled = khoaLuu; taiLai.disabled = false; }
    }
  };
  const khiNhap = () => {
    if (daDong || khoaLuu) return;
    const n = Number(o.value);
    bao.textContent = /^\d+$/.test(o.value) && Number.isInteger(n) && n >= 1024 && n <= 100000
      ? "" : "Nhập số nguyên từ 1.024 đến 100.000 token.";
  };
  const docLai = async () => {
    if (daDong || taiLai.disabled) return;
    khoaLuu = true; luu.disabled = true; taiLai.disabled = true; o.disabled = true;
    try {
      const kq = await cong.doc();
      if (daDong) return;
      // Cửa trình duyệt SDK 2.7 trả cau_hinh, không phải gia_tri của ngăn.
      const giaTri = kq?.cau_hinh;
      if (!kq || !("cau_hinh" in kq) || !("phien_ban_cau_hinh" in kq)) throw new Error();
      phienBan = kq.phien_ban_cau_hinh;
      o.value = String(giaTri?.ngan_sach_token_vao_toi_da ?? 16000);
      bao.textContent = giaTri?.ngan_sach_token_vao_toi_da == null
        ? "Engine chưa được cấu hình. Giá trị đang hiển thị là đề xuất; bấm Lưu để áp dụng." : "";
      khoaLuu = false;
    } catch {
      if (!daDong) bao.textContent = "Không đọc được cấu hình. Hãy tải lại cấu hình.";
    } finally {
      if (!daDong) { luu.disabled = khoaLuu; taiLai.disabled = false; o.disabled = false; }
    }
  };
  const dong = () => {
    daDong = true;
    form.removeEventListener("submit", khiLuu);
    o.removeEventListener("input", khiNhap);
    taiLai.removeEventListener("click", docLai);
    signal?.removeEventListener("abort", dong);
  };
  o.addEventListener("input", khiNhap);
  form.addEventListener("submit", khiLuu);
  taiLai.addEventListener("click", docLai);
  signal?.addEventListener("abort", dong, {once:true});
  await docLai();
  return dong;
}

export default nap;
