// DEMO: nạp đúng ES module và CSS đã khai, chặn mạng ngoài, SDK 2.7 giả.
// node e_ocr/tests/ui/chup_man.mjs <thư mục playwright-core có sẵn>
import assert from "node:assert/strict";
import {readFile, mkdir} from "node:fs/promises";
import {resolve} from "node:path";
import {pathToFileURL, fileURLToPath} from "node:url";

const thuVien = process.argv[2];
const {chromium} = thuVien ? await import(pathToFileURL(resolve(thuVien, "index.mjs"))) : await import("playwright-core");
const dich = new URL("../../docs/anh-man/", import.meta.url);
await mkdir(dich, {recursive:true});
const assets = new Map();
for (const ten of ["index.js", "cau_hinh.js", "style.css"]) {
  assets.set("/assets/demo/ui/" + ten, await readFile(new URL("../../goi/e_ocr/ui/" + ten, import.meta.url), "utf8"));
}
const browser = await chromium.launch({headless:true, args:["--disable-background-networking"]});
try {
  const context = await browser.newContext({viewport:{width:1160,height:1000},locale:"vi-VN",timezoneId:"Asia/Ho_Chi_Minh"});
  let mangNgoai = 0;
  await context.route("**/*", route => {
    const u = new URL(route.request().url());
    if (u.origin === "https://core.demo" && assets.has(u.pathname)) {
      return route.fulfill({body:assets.get(u.pathname), contentType:u.pathname.endsWith(".css") ? "text/css" : "application/javascript"});
    }
    mangNgoai++; return route.abort();
  });
  const page = await context.newPage(), loiTrang = [];
  page.on("pageerror", e => loiTrang.push(e.message));
  await page.setContent('<!doctype html><html lang="vi"><meta charset="utf-8"><title>DEMO — MAN OCR</title><body><p>DEMO · KttCore giả · Không kết nối nguồn OCR thật</p><main id="goc"></main></body></html>');
  await page.evaluate(async () => {
    const {hienThi} = await import("https://core.demo/assets/demo/ui/index.js");
    const luc = Date.parse("2026-12-02T12:38:00+07:00");
    let cauHinh = {abbyy:{bat:true,thu_muc_vao:"C:/DEMO/OCR/nhan",thu_muc_ra:"C:/DEMO/OCR/tra",thoi_han_giay:900,han_muc_trang_30_ngay:5000},
      tesseract:{duong_dan:"",ngon_ngu:"vie+eng"}}, phien=7;
    window.demo = {loiKiem:false,xungDot:false,soLuu:0};
    const sdk = {
      cau_hinh:{
        async doc() {return {cau_hinh:structuredClone(cauHinh),phien_ban_cau_hinh:phien};},
        async luu(moi,cu) {
          if (window.demo.xungDot || cu !== phien) throw {status:409};
          cauHinh=structuredClone(moi); window.demo.soLuu++;
          return {phien_ban_cau_hinh:++phien};
        },
      },
      ngan:{
        async tim(bang, loc, {gioi_han,tiep}) {
          if (gioi_han !== 100 || tiep !== null) throw Error("Sai hợp đồng phân trang DEMO.");
          if (bang === "han_muc_ngay") return {danh_sach:[{ngay:"2026-12-02",da_nhan:'{"0":1250}'}],tiep:null};
          if (bang !== "trang_thai_engine") throw Error("Sai ngăn DEMO.");
          const b = loc.ma === "abbyy" ? {abbyy_bat:true,luc_kiem:new Date(luc).toISOString()}
            : loc.ma === "han_muc" ? {dang_giu:'{"DEMO":2}'} : {so_luot:2,theo_ngay:'{"2026-12-01":1,"2026-12-02":1}'};
          return {danh_sach:[b],tiep:null};
        },
      },
      async thao_tac(ma) {
        const dat = !window.demo.loiKiem;
        return {trang_thai:"XONG",ket_qua:{dat,ma:ma === "kiem_hot_folder"
          ? dat ? "HOT_FOLDER_TRUY_CAP_DUOC" : "HOT_FOLDER_KHONG_TRUY_CAP"
          : dat ? "TESSERACT_DU_NGON_NGU" : "TESSERACT_CHUA_DUNG_DUOC"}};
      },
    };
    window.controller = new AbortController();
    window.man = await hienThi(document.getElementById("goc"), {sdk,engine:{ma:"e_ocr"},signal:window.controller.signal,
      goc_tai_nguyen:"https://core.demo/assets/demo/",dongHo:() => luc});
  });
  await page.waitForFunction(() => !!document.querySelector('link[rel="stylesheet"]')?.sheet);
  const chup = async ten => page.screenshot({path:fileURLToPath(new URL(ten,dich)),fullPage:true});
  await page.getByRole("button",{name:"Kiểm tra Hot Folder",exact:true}).click();
  await chup("01-abbyy-rong.png");
  await page.getByRole("tab",{name:"Tesseract dự phòng",exact:true}).click();
  await page.getByRole("button",{name:"Kiểm tra Tesseract",exact:true}).click();
  await chup("02-tesseract-rong.png");
  await page.getByRole("tab",{name:"Hạn mức ABBYY",exact:true}).click();
  await chup("03-han-muc-rong.png");
  await page.getByRole("button",{name:"Lưu cấu hình",exact:true}).click();
  assert.equal(await page.evaluate(() => window.demo.soLuu),1);
  await page.evaluate(() => {window.demo.xungDot=true;});
  await page.getByRole("button",{name:"Lưu cấu hình",exact:true}).click();
  assert.ok(await page.getByRole("button",{name:"Lưu cấu hình",exact:true}).isDisabled());
  await chup("04-cas.png");
  await page.evaluate(() => {window.demo.xungDot=false;window.demo.loiKiem=true;});
  await page.getByRole("button",{name:"Tải lại cấu hình",exact:true}).click();
  await page.setViewportSize({width:390,height:844});
  await page.getByRole("tab",{name:"ABBYY Hot Folder",exact:true}).click();
  await page.getByRole("button",{name:"Kiểm tra Hot Folder",exact:true}).click();
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await chup("05-abbyy-hep-loi.png");
  await page.getByRole("tab",{name:"Hạn mức ABBYY",exact:true}).click();
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await chup("06-han-muc-hep.png");
  await page.evaluate(() => window.controller.abort());
  assert.equal(await page.locator("#goc").innerText(),"");
  assert.deepEqual(loiTrang,[]); assert.equal(mangNgoai,0);
  console.log("[ĐẠT] Chromium + KttCore giả: ES module/CSS thật, ba thẻ, kiểm nguồn, lưu/CAS/tải lại, signal và màn 1160/390px; 6 ảnh DEMO, 0 mạng ngoài, 0 lỗi trang.");
} finally {await browser.close();}
