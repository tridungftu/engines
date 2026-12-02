import assert from "node:assert/strict";
import {readFile} from "node:fs/promises";
import test from "node:test";

const nguon = await readFile(new URL("../../goi/e_ocr/ui/cau_hinh.js", import.meta.url), "utf8");
const moduleCauHinh = "data:text/javascript;base64," + Buffer.from(nguon).toString("base64");
const diemVao = (await readFile(new URL("../../goi/e_ocr/ui/index.js", import.meta.url), "utf8"))
  .replace("'./cau_hinh.js'", JSON.stringify(moduleCauHinh));
const {hienThi} = await import("data:text/javascript;base64," + Buffer.from(diemVao).toString("base64"));
const khai = JSON.parse(await readFile(new URL("../../goi/e_ocr/engine.json", import.meta.url), "utf8"));
const schema = JSON.parse(await readFile(new URL("../../goi/e_ocr/cau_hinh.schema.json", import.meta.url), "utf8"));
globalThis.fetch = () => { throw Error("Không cho phép mạng trong test UI."); };

function kiemPhamVi(ten, loc) {
  const bang = khai.ngan_du_lieu.find(b => b.bang === ten);
  if (!bang || (bang.pham_vi === "phap_nhan" &&
      (typeof loc?.phap_nhan_id !== "string" || !loc.phap_nhan_id.trim()))) {
    throw Object.assign(Error("Thiếu phạm vi pháp nhân."), {ma: "NGAN_KHONG_HOP_LE"});
  }
}

class Nut {
  constructor(ten, doc) { this.tagName = ten; this.ownerDocument = doc; this.children = []; this.events = {}; this.chu = ""; }
  appendChild(n) { this.children.push(n); return n; }
  replaceChildren(...ds) { this.children = ds; this.chu = ""; }
  set textContent(v) { this.chu = String(v); this.children = []; }
  get textContent() { return this.chu + this.children.map(n => n.textContent).join(" "); }
  setAttribute(k, v) { this[k] = v; }
  getAttribute(k) { return this[k] ?? null; }
  focus() { this.ownerDocument.activeElement = this; }
  addEventListener(ten, ham, {signal} = {}) {
    this.events[ten] = ham;
    signal?.addEventListener("abort", () => { delete this.events[ten]; }, {once:true});
  }
  async bam(ten = "click") { await this.events[ten]?.({preventDefault() {}}); }
}
function tim(goc, ham) { return ham(goc) ? goc : goc.children.map(n => tim(n, ham)).find(Boolean); }
function duyet(goc) { return [goc, ...goc.children.flatMap(duyet)]; }

async function dung({cauHinh = {}, phien = 4, loiLuu = null, loiDoc = false, signal, docCho, luuCho, dungSdk = false, loiNgan = false, loiPhan = null, tt = null, chuaRo = null, bang = {}, thaoTac = async ma => ({dat: true, ma: ma === "kiem_hot_folder" ? "HOT_FOLDER_TRUY_CAP_DUOC" : "TESSERACT_DU_NGON_NGU"})} = {}) {
  let luc = Date.parse("2026-11-15T12:00:00Z"), soLuu = 0, daDong = false, chuKy;
  const lenh = [];
  const doc = {createElement: ten => new Nut(ten, doc)};
  const goc = new Nut("div", doc);
  let signalCong;
  const gia = {engine(ma, opts) {
    signalCong = opts?.signal;
    assert.equal(ma, "e_ocr");
    return {
      thao_tac: thaoTac ? async (...args) => {
        const kq = await thaoTac(...args);
        return kq?.trang_thai ? kq : {trang_thai: "XONG", ket_qua: kq};
      } : null,
      cau_hinh: {
        async doc() {
          if (docCho) await docCho;
          if (loiDoc) throw Error("DEMO đường dẫn riêng");
          return cauHinh == null ? null : {cau_hinh: structuredClone(cauHinh), phien_ban_cau_hinh: phien};
        },
        async luu(giaTri, phienCu) {
          soLuu++;
          if (luuCho) await luuCho;
          if (loiLuu) throw loiLuu;
          assert.equal(phienCu, phien);
          cauHinh = structuredClone(giaTri);
          phien = (phien ?? 0) + 1;
          return {phien_ban_cau_hinh: phien};
        },
      },
      ngan: {
        async doc(tenBang, id) {
          kiemPhamVi(tenBang, id);
          throw Error("Màn phải tìm theo khóa nghiệp vụ bằng tim, doc chỉ nhận ID.");
        },
        async tim(ten, loc, {gioi_han, tiep} = {}) {
          kiemPhamVi(ten, loc);
          lenh.push({ten, loc, tiep});
          if (loiNgan || loiPhan === ten) throw Error("DEMO lỗi nguồn riêng");
          assert.equal(gioi_han, 100);
          if (ten === "trang_thai_engine") {
            const khoa = loc;
            lenh.at(-1).khoa = khoa;
            assert.ok(["abbyy", "chua_ro", "han_muc"].includes(khoa.ma));
            if (loiPhan === khoa.ma) throw Error("DEMO lỗi nguồn riêng");
            const dangGiu = Object.assign({}, ...(bang.han_muc_ngay ?? []).map(b => b.dang_giu ?? {}));
            const b = khoa.ma === "han_muc" ? {dang_giu: JSON.stringify(dangGiu)}
              : khoa.ma === "abbyy" ? tt : chuaRo && {...chuaRo, so_luot: String(chuaRo.so_luot), theo_ngay: JSON.stringify(chuaRo.theo_ngay)};
            // API quản trị trả các hàng phẳng (không wrapper gia_tri của Python).
            return {danh_sach: b ? [b] : [], tiep:null};
          }
          const ds = (bang[ten] ?? []).filter(b => Object.entries(loc).every(([k, v]) => b[k] === v));
          const dau = Number(tiep ?? 0);
          // Chỉ trả một hàng để bắt buộc màn đọc hết phân trang.
          return {danh_sach: ds.slice(dau, dau + 1).map(b => ({gia_tri: {...b, da_nhan: JSON.stringify(b.da_nhan)}})), tiep: dau + 1 < ds.length ? String(dau + 1) : null};
        },
      },
    };
  }};
  const api = dungSdk ? gia.engine("e_ocr") : undefined;
  const man = await hienThi(goc, {KttCore: gia, sdk:api, engine:{ma:"e_ocr"}, signal,
    goc_tai_nguyen:"https://core.demo/assets/bam-demo/", dongHo: () => luc,
    lapLai(ham, n) { assert.equal(n, 30000); chuKy = ham; return 123; },
    dungLap(ma) { assert.equal(ma, 123); daDong = true; },
  });
  return {goc, man, lenh, signalCong: () => signalCong, ngan: gia.engine("e_ocr").ngan,
    input: ma => tim(goc, n => n.name === ma),
    form: () => tim(goc, n => n.tagName === "form"),
    button: text => tim(goc, n => n.tagName === "button" && n.textContent === text),
    cauHinh: () => cauHinh, soLuu: () => soLuu, daDong: () => daDong,
    doiLoi: v => {loiLuu = v;}, tienGio: n => {luc += n;}, chuKy: () => chuKy,
    doiLoiPhan: v => {loiPhan = v;},
  };
}

test("đọc đủ phân trang; cửa sổ đúng 30 ngày, trừ cả trang đang giữ; ẩn mã", async () => {
  const now = Date.parse("2026-11-15T12:00:00Z");
  const a = await dung({tt: {abbyy_bat: true, ly_do: "bat", luc_kiem: new Date(now).toISOString()}, bang: {
    han_muc_ngay: [
      {ngay: "2026-10-16", da_nhan: {43199: 99, 43200: 20, 43201: 3}, dang_giu: {}},
      {ngay: "2026-11-15", da_nhan: {43200: 1250}, dang_giu: {DEMO: 2}},
    ],
  }, chuaRo: {so_luot: 3, theo_ngay: {"2026-11-15": 2, "2026-11-14": 1},
    ma_tuong_quan: "MA_KY_THUAT_DEMO", ten_tep: "DEMO-ten-rieng", phap_nhan_id: "DEMO-phap-nhan"}});
  assert.match(a.goc.textContent, /Đã dùng 1\.253 trang/);
  assert.match(a.goc.textContent, /Đang giữ 2 trang · Còn lại 3\.745 trang/);
  assert.match(a.goc.textContent, /ABBYY: Bật/);
  assert.match(a.goc.textContent, /15\/11\/2026/);
  assert.match(a.goc.textContent, /Lượt 3/);
  assert.match(a.goc.textContent, /Có 3 lượt chưa rõ kết quả/);
  assert.match(a.goc.textContent, /Lượt 1 · 14\/11\/2026/);
  assert.doesNotMatch(a.goc.textContent, /MA_KY_THUAT|DEMO-ten-rieng|DEMO-phap-nhan|Lượt 4/);
  assert.ok(a.lenh.some(l => l.ten === "han_muc_ngay" && l.tiep === "1"));
  assert.ok(a.lenh.some(l => l.ten === "trang_thai_engine" && l.khoa?.ma === "chua_ro"));
  assert.ok(a.lenh.every(l => l.ten !== "luot_abbyy"));
  a.man.destroy(); assert.equal(a.daDong(), true); assert.equal(a.goc.textContent, "");
});

test("lưu tất cả trường bằng CAS, giữ tiếng Việt và phiên mới", async () => {
  const a = await dung();
  a.input("bat").checked = true;
  a.input("thu_muc_vao").value = "DEMO/nhan";
  a.input("thu_muc_ra").value = "DEMO/tra";
  a.input("thoi_han_giay").value = "120";
  a.input("han_muc_trang_30_ngay").value = "4000";
  a.input("duong_dan").value = "DEMO/tesseract";
  a.input("ngon_ngu").value = "vie+eng";
  await a.form().bam("submit");
  assert.deepEqual(a.cauHinh(), {abbyy: {bat: true, thu_muc_vao: "DEMO/nhan", thu_muc_ra: "DEMO/tra", thoi_han_giay: 120, han_muc_trang_30_ngay: 4000},
    tesseract: {duong_dan: "DEMO/tesseract", ngon_ngu: "vie+eng"}});
  assert.match(a.goc.textContent, /Đã lưu cấu hình OCR/);
  await a.form().bam("submit"); assert.equal(a.soLuu(), 2);
  a.man.destroy();
});

test("CAS xung đột: giữ nội dung, khóa lưu tới khi tải lại; không lộ lỗi kỹ thuật", async () => {
  const a = await dung({loiLuu: {ma: "NGAN_XUNG_DOT", message: "DEMO lỗi riêng"}});
  a.input("ngon_ngu").value = "eng";
  await a.form().bam("submit");
  assert.match(a.goc.textContent, /Cấu hình đã được người khác sửa/);
  assert.doesNotMatch(a.goc.textContent, /NGAN_XUNG_DOT|lỗi riêng/);
  assert.equal(a.input("ngon_ngu").value, "eng");
  await a.form().bam("submit"); assert.equal(a.soLuu(), 1);
  a.doiLoi(null);
  await a.button("Tải lại cấu hình").bam();
  assert.equal(a.input("ngon_ngu").value, "vie+eng");
  await a.form().bam("submit"); assert.equal(a.soLuu(), 2);
  a.man.destroy();
});

test("từ chối số ngoài trần và không gửi API", async () => {
  const a = await dung();
  for (const [ma, v] of [["han_muc_trang_30_ngay", "5001"], ["thoi_han_giay", "1.5"]]) {
    a.input(ma).value = v;
    await a.form().bam("submit");
    const loi = tim(a.goc, n => n.id === `ocr-${ma}-loi`);
    assert.match(loi.textContent, /phải là số nguyên/);
    assert.equal(a.input(ma)["aria-invalid"], "true");
    a.input(ma).value = ma === "thoi_han_giay" ? "900" : "5000";
  }
  assert.equal(a.soLuu(), 0); a.man.destroy();
});

test("trạng thái từ engine, không suy từ công tắc; hết hạn phải báo chưa cập nhật", async () => {
  const a = await dung({cauHinh: {abbyy: {bat: true}}, tt: {
    abbyy_bat: false, ly_do: "khong_ket_noi", luc_kiem: "2026-11-15T12:00:00Z",
  }});
  assert.match(a.goc.textContent, /ABBYY: Tắt — không truy cập được thư mục/);
  a.tienGio(91000); await a.man.refresh();
  assert.match(a.goc.textContent, /ABBYY: chưa có cập nhật gần đây/);
  a.man.destroy();
});

test("cấu hình mới dùng phiên null; lỗi đọc không cho ghi đè", async () => {
  const a = await dung({cauHinh: null, phien: null});
  await a.form().bam("submit"); assert.equal(a.soLuu(), 1); a.man.destroy();
  const b = await dung({loiDoc: true, loiNgan: true});
  assert.match(b.goc.textContent, /Chưa đọc được cấu hình/);
  assert.match(b.goc.textContent, /Chưa đọc được hạn mức/);
  await b.form().bam("submit"); assert.equal(b.soLuu(), 0); b.man.destroy();
});

test("nội dung lạ chỉ vào ô chữ, mã màn không dùng mạng hoặc thực thi HTML", async () => {
  assert.doesNotMatch(nguon, /\b(?:fetch|XMLHttpRequest|WebSocket|eval)\s*\(|\.innerHTML\s*=/);
  const a = await dung({cauHinh: {abbyy: {thu_muc_vao: '<img src=x onerror="DEMO">'}}});
  assert.equal(a.input("thu_muc_vao").value, '<img src=x onerror="DEMO">');
  assert.ok(duyet(a.goc).every(n => n.tagName !== "img")); a.man.destroy();
});

test("KttCore giả từ chối bảng pháp nhân thiếu ngữ cảnh", async () => {
  const a = await dung();
  for (const phap_nhan_id of [undefined, null, "", "   ", 1]) {
    const loc = {phap_nhan_id};
    await assert.rejects(a.ngan.doc("luot_abbyy", loc), {ma: "NGAN_KHONG_HOP_LE"});
    await assert.rejects(a.ngan.tim("luot_abbyy", loc, {gioi_han: 100}), {ma: "NGAN_KHONG_HOP_LE"});
  }
  assert.deepEqual(await a.ngan.tim("luot_abbyy", {phap_nhan_id: "DEMO-P"}, {gioi_han: 100}),
    {danh_sach: [], tiep: null});
  a.man.destroy();
});

for (const phan of ["abbyy", "han_muc_ngay", "chua_ro"]) {
  test(`lỗi riêng ${phan} không làm mất hai phần khác; tải lại khôi phục`, async () => {
    const a = await dung({loiPhan: phan,
      tt: {abbyy_bat: true, luc_kiem: "2026-11-15T12:00:00Z"},
      chuaRo: {so_luot: 1, theo_ngay: {"2026-11-15": 1}}});
    assert.match(a.goc.textContent, phan === "abbyy" ? /Chưa đọc được trạng thái ABBYY/ : /ABBYY: Bật/);
    assert.match(a.goc.textContent, phan === "han_muc_ngay" ? /Chưa đọc được hạn mức/ : /Đã dùng 0 trang/);
    assert.match(a.goc.textContent, phan === "chua_ro" ? /Chưa đọc được các lượt chưa rõ/ : /Lượt 1/);
    assert.doesNotMatch(a.goc.textContent, /lỗi nguồn riêng/);
    a.doiLoiPhan(null); await a.man.refresh();
    assert.doesNotMatch(a.goc.textContent, /Chưa đọc được/);
    a.man.destroy();
  });
}

test("ngôn ngữ là ô chọn đúng enum; từ chối giá trị ngoài danh sách", async () => {
  const a = await dung();
  const input = a.input("ngon_ngu");
  assert.equal(input.tagName, "select");
  assert.deepEqual(input.children.map(n => n.value), schema.properties.tesseract.properties.ngon_ngu.enum);
  assert.equal(input.value, "vie+eng");
  input.value = "fra";
  await a.form().bam("submit"); assert.equal(a.soLuu(), 0);
  for (const v of ["vie", "eng", "vie+eng", "eng+vie"]) {
    input.value = v;
    await a.form().bam("submit");
    assert.equal(a.cauHinh().tesseract.ngon_ngu, v);
  }
  assert.equal(a.soLuu(), 4); a.man.destroy();
});

for (const [nhom, nut, maDat, maLoi] of [
  ["abbyy", "Kiểm tra Hot Folder", "HOT_FOLDER_TRUY_CAP_DUOC", "HOT_FOLDER_KHONG_TRUY_CAP"],
  ["tesseract", "Kiểm tra Tesseract", "TESSERACT_DU_NGON_NGU", "TESSERACT_CHUA_DUNG_DUOC"],
]) {
  test(`${nut}: gửi bản nháp đúng nhóm, không lưu, có thành công và thất bại`, async () => {
    let dat = true;
    const a = await dung({thaoTac: async (ma, dauVao) => {
      assert.equal(ma, nhom === "abbyy" ? "kiem_hot_folder" : "kiem_tesseract");
      assert.deepEqual(Object.keys(dauVao), [nhom]);
      assert.equal(dauVao[nhom][nhom === "abbyy" ? "thu_muc_vao" : "ngon_ngu"], nhom === "abbyy" ? "C:/DEMO/nhan" : "eng");
      return {dat, ma: dat ? maDat : maLoi, thong_diep: "DEMO-khoa-bi-mat-khong-hien"};
    }});
    a.input("thu_muc_vao").value = "C:/DEMO/nhan";
    a.input("thu_muc_ra").value = "C:/DEMO/tra";
    a.input("ngon_ngu").value = "eng";
    await a.button(nut).bam();
    assert.ok(duyet(a.goc).some(n => n["data-muc"] === "dat"));
    assert.match(a.goc.textContent, nhom === "abbyy" ? /Truy cập được thư mục · chưa xác nhận FineReader/ : /Dùng được · đủ ngôn ngữ/);
    dat = false;
    await a.button(nut).bam();
    assert.ok(duyet(a.goc).some(n => n["data-muc"] === "loi"));
    assert.match(a.goc.textContent, nhom === "abbyy" ? /Không truy cập được thư mục/ : /Chưa dùng được/);
    assert.doesNotMatch(a.goc.textContent, /DEMO-khoa-bi-mat|HOT_FOLDER_|TESSERACT_/);
    assert.equal(a.soLuu(), 0);
    assert.equal(a.cauHinh().abbyy, undefined);
    a.man.destroy();
  });

  test(`${nut}: lỗi Core không lộ ngoại lệ, bấm lại được`, async () => {
    const a = await dung({cauHinh: {abbyy: {thu_muc_vao: "C:/DEMO/nhan", thu_muc_ra: "C:/DEMO/tra"}},
      thaoTac: async () => { throw Error("DEMO-duong-dan-khoa-rieng"); }});
    await a.button(nut).bam();
    assert.match(a.goc.textContent, /Không kiểm tra được nguồn/);
    assert.doesNotMatch(a.goc.textContent, /DEMO-duong-dan-khoa-rieng/);
    assert.equal(a.button(nut).disabled, false);
    a.man.destroy();
  });
}

test("lỗi từng trường khi nhập; số trống, thiếu thư mục, đường dẫn quá dài không gọi Core", async () => {
  let soKiem = 0;
  const a = await dung({thaoTac: async () => { soKiem++; }});
  a.input("thoi_han_giay").value = "";
  await a.input("thoi_han_giay").bam("input");
  assert.match(tim(a.goc, n => n.id === "ocr-thoi_han_giay-loi").textContent, /Thời hạn phải là số nguyên/);
  await a.form().bam("submit"); assert.equal(a.soLuu(), 0);
  a.input("thoi_han_giay").value = "900";
  await a.input("thoi_han_giay").bam("input");
  assert.doesNotMatch(a.goc.textContent, /Cần sửa các trường được đánh dấu/);
  await a.button("Kiểm tra Hot Folder").bam();
  assert.equal(soKiem, 0);
  assert.equal(a.input("thu_muc_vao")["aria-invalid"], "true");
  a.input("duong_dan").value = "x".repeat(4097);
  await a.button("Kiểm tra Tesseract").bam(); assert.equal(soKiem, 0);
  a.man.destroy();
});

test("kiểm đang chạy chặn bấm trùng; đổi ô bỏ kết quả cũ và cho kiểm lại", async () => {
  let tra, soKiem = 0;
  const a = await dung({thaoTac: () => { soKiem++; return new Promise(r => {tra = r;}); }});
  const nut = a.button("Kiểm tra Tesseract");
  const doi = nut.bam();
  assert.equal(nut.disabled, true);
  await nut.bam(); assert.equal(soKiem, 1);
  a.input("ngon_ngu").value = "eng";
  await a.input("ngon_ngu").bam("input");
  tra({dat: true, ma: "TESSERACT_DU_NGON_NGU"}); await doi;
  assert.match(a.goc.textContent, /Cấu hình đã đổi, cần kiểm tra lại/);
  assert.doesNotMatch(a.goc.textContent, /Dùng được · đủ ngôn ngữ/);
  assert.equal(nut.disabled, false);
  const doiMoi = nut.bam();
  a.man.destroy();
  tra({dat: true, ma: "TESSERACT_DU_NGON_NGU"}); await doiMoi;
  assert.equal(a.goc.textContent, "");
});

test("CAS dạng HTTP 409 và lỗi lưu thông thường không mất nội dung", async () => {
  const a = await dung({loiLuu: {status: 409}});
  await a.form().bam("submit");
  assert.equal(a.button("Lưu cấu hình").disabled, true);
  assert.equal(a.button("Tải lại cấu hình").disabled, false);
  a.doiLoi(Error("DEMO-loi-bi-mat"));
  await a.button("Tải lại cấu hình").bam();
  await a.form().bam("submit");
  assert.match(a.goc.textContent, /Chưa lưu được cấu hình/);
  assert.equal(a.button("Lưu cấu hình").disabled, false);
  assert.doesNotMatch(a.goc.textContent, /DEMO-loi-bi-mat/);
  a.man.destroy();
});

test("Core chưa có thao tác, sai phong bì hoặc quá hạn không báo thành công giả", async () => {
  for (const thaoTac of [null, async () => ({dat: false, ma: "TESSERACT_DU_NGON_NGU"}),
    async () => ({dat: true, ma: "HOT_FOLDER_TRUY_CAP_DUOC"}),
    async () => ({dat: false, ma: "TESSERACT_QUA_THOI_HAN"})]) {
    const a = await dung({thaoTac});
    await a.button("Kiểm tra Tesseract").bam();
    assert.ok(!duyet(a.goc).some(n => n["data-muc"] === "dat"));
    assert.match(a.goc.textContent, thaoTac === null ? /Chờ Core hỗ trợ/ : /Chưa nhận được kết quả|quá thời hạn/);
    a.man.destroy();
  }
});

test("OCR không có ô bí mật: không đọc két, không hiện hay gửi giá trị bí mật ngoài schema", async () => {
  // UI-OCR không khai bí mật nên không có đường hiện cả khóa hoặc bốn ký tự cuối.
  // Quy tắc chỉ hiện bốn ký tự cuối áp dụng màn Cloud ở lát UI-AI-2.
  assert.deepEqual(khai.bi_mat, []);
  assert.doesNotMatch(nguon, /\.bi_mat\b|type\s*=\s*["']password/);
  const a = await dung({cauHinh: {khoa: "DEMO_SECRET_8QAA", abbyy: {khoa: "DEMO_SECRET_8QAA"}}});
  assert.doesNotMatch(a.goc.textContent, /DEMO_SECRET|8QAA/);
  await a.form().bam("submit");
  assert.doesNotMatch(JSON.stringify(a.cauHinh()), /DEMO_SECRET|8QAA/);
  a.man.destroy();
});

test("schema mọi cấp có mô tả, ví dụ; annotation không đổi hợp đồng xử lý", () => {
  function kiem(s) {
    assert.ok(s.title?.length && s.description?.length && s.examples?.length);
    for (const con of Object.values(s.properties ?? {})) kiem(con);
  }
  kiem(schema);
  assert.match(schema.description, /Cấu trúc:.*abbyy.*thoi_han_giay.*tesseract.*Ví dụ đầy đủ/);
  assert.doesNotMatch(nguon, /\bAnh\s+(?:hãy|cần|vào)|\bbạn\b/);
});

test("MAN: ba thẻ, bàn phím, CSS khai ngoài và sdk Core cấp", async () => {
  const a = await dung({dungSdk:true});
  const tabs = duyet(a.goc).filter(n => n.role === "tab");
  const panels = duyet(a.goc).filter(n => n.role === "tabpanel");
  assert.equal(tabs.length, 3);
  assert.deepEqual(panels.map(n => n.hidden), [false, true, true]);
  await tabs[1].bam();
  assert.deepEqual(panels.map(n => n.hidden), [true, false, true]);
  tabs[1].events.keydown({key:"End", preventDefault() {}});
  assert.equal(a.goc.ownerDocument.activeElement, tabs[2]);
  assert.equal(tabs[2]["aria-selected"], "true");
  assert.ok(duyet(a.goc).some(n => n.tagName === "link" && n.href === "https://core.demo/assets/bam-demo/ui/style.css"));
  assert.ok(duyet(a.goc).every(n => !["script", "style"].includes(n.tagName)));
  a.man.dung(); a.man.dung();
  assert.equal(a.goc.textContent, "");
});

for (const ma of ["kiem_hot_folder", "kiem_tesseract"]) {
  test(`MAN: ${ma} đang chạy/lỗi/quá hạn không báo đạt, không gửi trùng`, async () => {
    const ten = ma === "kiem_hot_folder" ? "Kiểm tra Hot Folder" : "Kiểm tra Tesseract";
    for (const trang_thai of ["DANG_CHAY", "LOI", "HUY"]) {
      let soLan = 0;
      const a = await dung({cauHinh:{abbyy:{thu_muc_vao:"C:/DEMO/nhan",thu_muc_ra:"C:/DEMO/tra"}},
        thaoTac: async () => {soLan++; return {trang_thai, loi:{ma:"QUA_THOI_HAN",thong_diep:"DEMO-bi-mat"}};}});
      await a.button(ten).bam();
      assert.equal(duyet(a.goc).some(n => n["data-muc"] === "dat"), false);
      assert.doesNotMatch(a.goc.textContent, /DEMO-bi-mat|QUA_THOI_HAN/);
      if (trang_thai === "DANG_CHAY") {
        assert.match(a.goc.textContent, /Core đang kiểm tra/);
        await a.button(ten).bam(); assert.equal(soLan,1);
      }
      a.man.dung();
    }
  });
}

test("MAN: signal hủy SDK, timer, sự kiện và bỏ phản hồi thao tác đến muộn", async () => {
  const controller = new AbortController();
  let tra, signalTac;
  const a = await dung({signal:controller.signal, thaoTac: (_, __, opts) => {
    signalTac = opts.signal; return new Promise(r => {tra=r;});
  }});
  const bam = a.button("Kiểm tra Tesseract");
  const doi = bam.bam();
  controller.abort();
  assert.equal(signalTac.aborted,true);
  assert.equal(a.daDong(),true);
  tra({dat:true,ma:"TESSERACT_DU_NGON_NGU"}); await doi;
  await bam.bam();
  await a.chuKy()();
  assert.equal(a.goc.textContent, "");
  assert.equal(a.goc.children.length, 0);
});

test("MAN: hủy khi đang khởi tạo không dựng lại màn hoặc tạo timer", async () => {
  const controller = new AbortController();
  let tra;
  const cho = new Promise(r => {tra=r;});
  const doi = dung({signal:controller.signal,docCho:cho});
  controller.abort(); tra();
  const a = await doi;
  assert.equal(a.goc.children.length,0);
  assert.equal(a.chuKy(),undefined);
  a.man.dung();
});

test("MAN: hủy khi đang lưu không vẽ thông báo hay đọc ngăn tiếp", async () => {
  const controller = new AbortController();
  let tra;
  const cho = new Promise(r => {tra=r;});
  const a = await dung({signal:controller.signal,luuCho:cho});
  const doi = a.form().bam("submit");
  const soDoc = a.lenh.length;
  controller.abort(); tra(); await doi;
  assert.equal(a.goc.children.length,0);
  assert.equal(a.lenh.length,soDoc);
});
