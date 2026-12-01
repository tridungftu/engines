# Đọc XML, kiểm kê ZIP, bảng kê XLSX và bản xem PDF

Gói SDK 2.2.0, phiên bản 1.2.0; `hoa_don.doc_xml@2` nhận một XML, `hoa_don.doc_zip@1` nhận ZIP; cả hai trả `truong` và tham chiếu JSON chi tiết. `hoa_don.bang_ke_xlsx@1` nhận kết quả bước đọc để tạo XLSX. `hoa_don.dung_pdf@1` nhận XML/ZIP để dựng bản xem khi được gọi. Bộ đọc hỗ trợ profile `DEMO_M2_XML_QD1271_FIELDS_V1` và `TCT_TT78_HDON_V1` (HD-P78). Đã kiểm bằng Core giả (CoreGia), chưa nghiệm thu Core thật/quyền kho tệp hoặc Excel app.

## Profile TT78 — HD-P78

`TCT_TT78_HDON_V1` đọc cấu trúc công bố `HDon/DLHDon/{TTChung,NDHDon}` không namespace nghiệp vụ. Tự chọn theo `TTChung/PBan` thuộc `2.0.0`, `2.0.1`, `2.1.0`, `2.1.1`; có `THDon` mà thiếu PBan thì vẫn đọc kèm cảnh báo thiếu trường. PBan `DEMO` giữ đường đọc cũ. Version khác trả mã ngoài profile. Không strip namespace hay tìm field bằng descendant search.

Tên gọi TT78 chỉ họ XML được yêu cầu, không khẳng định Thông tư 78/QĐ 1450 còn hiệu lực. Đã đối chiếu bản công bố QĐ 1233/QĐ-CT ngày 27/08/2026: thay QĐ 1306/2025, tiếp nhận song song 2.1.0/2.1.1 đến hết 31/12/2026. Chi tiết nguồn, URL và SHA-256 ở `NGUON.md`; tài liệu công bố tải về nằm ngoài gói tại `e_hoa_don/docs/nguon-hd-p78/`.

Giữ nguyên bốn khai báo năng lực và toàn bộ `truong_ra`. Trong JSON chi tiết v1 hiện có:

- `header_fields`: thêm phần tử cho tên hóa đơn, tỷ giá, thanh toán, tên/MST/địa chỉ hai bên, `MCCQT`, `DLQRCode`; giữ occurrence và locator tường minh.
- `lines[].fields`: giữ STT/tính chất/mã/tên/ĐVT/số lượng/đơn giá/thành tiền/thuế suất, thêm `TLCKhau`, `STCKhau`.
- `money.fields`, `money.tax_components`, `relations.items`: tổng nguồn, tiền bằng chữ, tổng chiết khấu, bảng thuế suất và quan hệ thay thế/điều chỉnh. Không tính lại số thiếu, không sửa tổng mâu thuẫn.

Số nguồn của TT78 giữ nguyên chuỗi trong occurrence và `DecimalFact.exact_text`, gồm số 0 đầu, dấu âm của zero và toàn bộ chữ số thập phân. `exact_value` là Decimal exact (JSON biểu diễn thập phân chuẩn). Trường SDK tiền vẫn giữ miền 18/6 trên giá trị chuẩn; trong miền trả chuỗi Decimal chuẩn và mã tiền tệ, ngoài miền trả null có cảnh báo. Số nguồn có số 0 thừa ở đầu được cảnh báo `TT78_NUMBER_NONCANONICAL`; JSON chi tiết và XLSX giữ chuỗi nguồn. Schema ZIP v1 giữ nguyên pattern cũ của ba trường tiền; chưa có căn cứ công bố xác nhận số 0 đầu để nới pattern. Không thêm key/schema version. Bảng kê dùng cột hiện có; PDF hiển thị tên/địa chỉ hai bên, tiền bằng chữ và mã CQT nếu có.

`DSCKS` (kể cả namespace XMLDSig/XAdES), `TTKhac`/`TTin` và khối chưa đọc được bỏ qua, không làm lỗi cả hóa đơn. Mã cố định `TT78_SIGNATURE_IGNORED`, `TT78_EXTENSION_IGNORED`, `TT78_UNKNOWN_IGNORED` ghi tổng số phần tử bị bỏ qua trong `issues[].message` (gồm cả gốc khối, không đếm trùng subtree); thuộc tính chưa đọc dùng `TT78_ATTRIBUTE_IGNORED`. Không đưa nội dung hay tên phần tử lạ vào câu cảnh báo. Không diễn giải chữ ký hay lấy chứng thư ra làm bằng chứng.

**Chưa kiểm chữ ký số; không xác thực chữ ký số. Chưa chạy với hóa đơn thật.** Mỗi kết quả TT78 luôn có `TT78_SIGNATURE_UNCHECKED`, kể cả không có DSCKS; PDF cũng ghi rõ chưa kiểm chữ ký. Thuế `UNKNOWN`, nghiệp vụ `NOT_PERFORMED`, identity/semantic digest chưa được cấp cho profile này. Bộ mẫu hoàn toàn giả, có nhãn DEMO; không dùng hồ sơ thật.

Chưa tải được XSD công bố từ hai cổng thuế trong phiên HD-P78, nên **chưa kiểm hợp lệ bằng XSD**; không dùng schema tự viết hoặc schema nhà cung cấp để thay bằng chứng này. Đã đối chiếu field/path theo tài liệu công bố và kiểm bằng oracle literal. XML hỏng, DOCTYPE/entity, encoding lạ và các trần bytes/1.000 dòng/JSON vẫn bị chặn như trước; không trả tập con khi vượt trần.

## Dữ liệu vào và ra

Đầu vào là tham chiếu tệp của Core, MIME `application/xml` hoặc `text/xml`, tối đa 16 MiB; handler đọc tối đa 16 MiB + 1 trước parse. Thời hạn bước 600 giây, hỗ trợ hủy qua SDK. Không nhận đường dẫn máy hoặc context từ tham số; `tham_so` và `loai_du_lieu_rieng` đều rỗng.

Trần vận hành **1.000 dòng hàng hóa (`HHDVu`) trên một XML**. Lý do: mỗi dòng sinh nhiều DTO/occurrence/locator trong JSON; kiểm HD-0 đã ghi nhận ca 200.000 dòng mất 66 giây và giới hạn 32 MiB chỉ chặn sau khi dựng JSON. Chọn 1.000 để giới hạn sớm mức khuếch đại theo số dòng trong đợt DEMO, chưa có corpus thật để hiệu chỉnh; đây không phải giới hạn pháp lý của hóa đơn. XML parser tiền kiểm chỉ đếm sự kiện mở phần tử, không dựng cây/DTO/JSON, dừng ngay ở dòng 1.001 bằng `LoiNghiepVu("HD_QUA_NHIEU_DONG_HANG", "Tệp XML vượt giới hạn 1.000 dòng hàng hóa. Anh hãy gửi tệp ít dòng hơn.")`. Đếm mọi phần tử `HHDVu` không namespace, gồm dòng rỗng hoặc trùng STT/mã hàng; không đếm chuỗi trong comment/CDATA, không cắt dòng. Bộ đọc strict vẫn kiểm path/namespace và bảo toàn occurrence cho đầu vào trong trần.

18 trường trả về đúng phiếu giao §2.2:

| Trường | Kiểu |
|---|---|
| `mau_so`, `ky_hieu`, `so_hoa_don` | `van_ban` |
| `ngay_lap` | `ngay` (`YYYY-MM-DD`) |
| `ma_so_thue_ban`, `ma_so_thue_mua`, `don_vi_tien` | `van_ban` |
| `tien_truoc_thue`, `tien_thue`, `tong_thanh_toan` | `so_tien` |
| `so_dong` | `so` |
| `can_kiem_tra` | `co_khong` |
| `canh_bao`, `nguon_doc`, `phien_ban_engine`, `bam_dau_vao` | `van_ban` |
| `tep_xml`, `chi_tiet_nguon` | `tep` |

Số hóa đơn giữ chuỗi và số 0 đầu. Tiền lấy đúng nguồn, ví dụ `{"so":"1000000.123456","tien_te":"VND"}`, chuyển Decimal bằng `format(value, "f")`; không float/round/tính lại tổng. Thiếu, sai, trùng hoặc mixed content thì trả `null`; thiếu currency không mặc định VND. Vượt miền 18 chữ số phần nguyên/6 chữ số thập phân: trường tiền là `null`, số exact và issue vẫn trong báo cáo. Tổng mâu thuẫn giữ các số nguồn và bật cảnh báo; `tien_truoc_thue` bao gồm phần không chịu thuế theo `TgTCThue`.

`tep_xml` giữ nguyên đối tượng tệp đầu vào, không yêu cầu UUID hoặc upload lại XML. `chi_tiet_nguon` là tham chiếu upload thành công của tệp `hoa-don-chi-tiet.json` (MIME `application/json`). Không trả kết quả nếu upload lỗi. Báo cáo kỹ thuật có schema `contract/bao_cao_xml.schema.json`, phiên bản 1: nguồn/phiên bản/băm bytes, tham chiếu XML và `chi_tiet_nguon = ra_json(InvoiceReadResult)`; `van_de_phep_chieu` bổ sung issue của phép chiếu. Không tự tham chiếu ID báo cáo. Giữ occurrence, thứ tự dòng, locator, hash, raw_ref, Decimal exact, money/relations và lý do ứng viên; loại raw bytes khỏi JSON. Trần JSON kỹ thuật 32 MiB là giới hạn đề xuất chưa đo trên corpus lớn, vượt thì từ chối trước upload.

SDK hiện chưa có cửa context nghiệp vụ được kiểm quyền. Handler luôn truyền `context=None`: đọc nguồn có thể `XONG` nhưng `can_kiem_tra=true`, giữ `CONTEXT_ABSENT`, `IDENTITY_UNRESOLVED`, định danh và semantic digest `null`. Thuế luôn `UNKNOWN`, ghi nhận nghiệp vụ `NOT_PERFORMED`. Đây là bước đọc kỹ thuật; không chứng nhận chữ ký số, hợp lệ thuế hoặc đủ điều kiện hạch toán.

XML hỏng trả `HD_XML_KHONG_DOC_DUOC`; encoding/DOCTYPE/namespace/path ngoài profile trả `HD_XML_NGOAI_PROFILE`. Bytes thực vượt 16 MiB trả `HD_XML_QUA_LON`; JSON vượt 32 MiB trả `HD_KET_QUA_QUA_LON` trước upload. Trần dòng không thay trần bytes/JSON: nhiều occurrence hoặc nội dung dài vẫn có thể vượt 32 MiB dù ít dòng. Các lỗi dùng `LoiNghiepVu`, câu tiếng Việt cố định không chứa nội dung/đường nguồn. Cảnh báo chỉ gồm mã do lõi sinh và câu cố định; chi tiết kỹ thuật được lưu trong kho tệp Core.

## Cấu hình máy

Helper cấu hình giữ thứ tự `KTT_ENGINE_CAU_HINH` → `PROGRAMDATA` → `/var/lib/KhoTriThuc/engines/e_hoa_don/cau_hinh.json` khi thiếu `PROGRAMDATA` và không phải Windows; Windows thiếu biến vẫn dùng `C:/ProgramData/KhoTriThuc/engines/e_hoa_don/cau_hinh.json`.

XML không cần cấu hình. Không đọc cấu hình ở import/khởi động/handler XML, không tạo `kho_tam`, thư mục dữ liệu hoặc tệp cấu hình mặc định.

`cau_hinh_may.py`, schema và các test cấu hình cũ được giữ làm lịch sử, chờ chuyển `LUU-TRU/` ở lát sau; không được dùng làm nguồn cấu hình theo quyết định 15/11/2026. `chay.py` không import/nạp tệp này. XML/ZIP/bảng kê không cần cấu hình, dữ liệu bền hoặc ngăn; khi có nhu cầu lưu về sau, dùng ngăn Core qua SDK 2.2.0.

## ZIP qua SDK — HD-6

`hoa_don.doc_zip@1` nhận `tep`, MIME `application/zip` hoặc `application/x-zip-compressed`, tối đa 20 MiB, thời hạn 600 giây, hủy được; `tham_so: []`, không loại riêng. Handler đọc qua `viec.mo_tep`, kiểm bytes thực (kể cả metadata sai/luồng khối ngắn), truyền kiểm hủy qua từng entry/chunk, kiểm hủy trước upload và trả. `e_hoa_don.zip.doc_zip` tái dùng lõi HD-5 trong RAM. Báo cáo `hoa-don-goi-chi-tiet.json` được tải bằng `viec.tai_tep_ra` rồi mới trả 13 trường tĩnh §2.4; giữ nguyên `tep_zip`, băm bytes ZIP thực. Schema `contract/bao_cao_zip.schema.json` phiên bản 1. Khai báo và handler `doc_xml@2` giữ nguyên.

Trường ZIP: `tep_zip`, `chi_tiet_nguon` (`tep`); `so_tep`, `so_doc_duoc`, `so_loi`, `so_khong_ho_tro`, `so_trung_noi_dung` (`so`); `da_doc_het`, `can_kiem_tra` (`co_khong`); `canh_bao`, `bam_dau_vao`, `nguon_doc`, `phien_ban_engine` (`van_ban`). `nguon_doc=zip_xml_strict`. Không tạo tham chiếu kho tệp cho entry, không gọi engine khác hoặc nhận vào nghiệp vụ. SDK báo `XONG` chỉ nghĩa là đã trả báo cáo; lỗi/hủy/mất lease/upload thất bại không thành `XONG`, lỗi cục bộ không dùng `ChuaRo`.

Tái dùng `doc_goi_hoa_don_zip`, parser strict/DTO và phép chiếu XML hiện có. Duyệt central directory theo ordinal 1-based, mở bằng `ZipInfo`; tên gốc `orig_filename` giữ cả dấu `\` trên Windows. Thư mục báo riêng; từng entry lỗi, PDF và mọi bản trùng đều được giữ. Tên trùng nhận diện sau NFC/casefold, không dùng tên làm khóa hoặc ghi đè nội dung. Tên `../`, tuyệt đối, symlink và ZIP lồng chỉ kiểm kê/băm, không parse hay giải nén đệ quy. Chỉ method STORED/DEFLATE được đọc có trần; method khác báo chưa hỗ trợ, không cấp băm.

Băm SHA-256 lấy từ bytes giải nén đã đọc hết và kiểm CRC. CRC lỗi, mã hóa/không mở được, sai độ dài hoặc luồng chưa kết thúc: `bam=null`, `kich_thuoc=null` và lý do cố định; không băm phần đầu. Tệp XML hỏng nhưng đọc đủ/CRC đúng vẫn có băm. Binding nguồn gồm tham chiếu ZIP, băm gói, ordinal, tên và băm entry; không tạo `tep_id` của entry.

Trần: ZIP 20 MiB (20.971.520 byte), 1.000 entry kể cả thư mục, 16 MiB/tệp, tổng giải nén 128 MiB, 1.000 HHDVu/XML và JSON UTF-8 32 MiB. Kiểm metadata rồi đếm bytes thực, kể cả chunk lỗi CRC/non-XML/trùng; dùng gate HHDVu sẵn có trước DTO. Trần bổ sung chống bom nén **1.000:1** (lựa chọn kỹ thuật HD-5, chưa đo corpus): **một entry vượt tỉ lệ này, kể cả tệp không phải XML, làm từ chối cả việc**. Vượt bất kỳ trần nào: toàn việc lỗi `HD_ZIP_VUOT_GIOI_HAN`, câu “Gói ZIP vượt giới hạn xử lý. Anh hãy gửi gói nhỏ hơn.” ZIP không kiểm kê được: `HD_ZIP_KHONG_DOC_DUOC`, câu “Không kiểm kê được gói ZIP. Anh hãy kiểm tra lại tệp.” Không trả tập con hoặc cắt JSON.

Lớp đọc chặn việc `ZipExtFile` tự cắt theo `file_size` giả bằng các hook bộ nhớ `_left`/`_update_crc`, xác nhận EOF/độ dài sau đọc. Dùng `_EndRecData` của stdlib để đối chiếu số entry EOCD/central directory và từ chối ZIP nhiều đĩa; kiểm lại các hook bằng test hồi quy khi nâng Python. Không dùng API này để mở đường máy. Hủy/mất lease từ callback đi xuyên ra ngoài, chỉ lỗi đọc ZIP được báo cục bộ. Không tệp tạm hoặc lưu bền.

`da_doc_het` được tính từ kiểm kê và băm, không kế thừa `artifact_coverage=COMPLETE`; gói rỗng/chỉ thư mục/lỗi/chưa hỗ trợ trả false. Dấu trùng tách khỏi trạng thái đọc. Context luôn `None`; `do_du_ky_tai=UNKNOWN`, thuế `UNKNOWN`, ghi nhận `NOT_PERFORMED`. Báo cáo kỹ thuật không chứng minh đủ kỳ hoặc được nhận vào nghiệp vụ. Cảnh báo Python khi mở/đọc entry được chặn trong `warnings.catch_warnings` và đổi thành lỗi đọc ZIP cục bộ; giữ entry, không phát tên ra stderr. Tên entry chỉ nằm trong metadata báo cáo, không chèn vào tiến độ/câu lỗi.

## Cài và kiểm offline

Python ≥ 3.11; runtime chỉ stdlib + SDK đã ghim trong `requirements.lock`. Wheel ở `docs/goi-gui-engine/sdk-2.2.0/` của repo, đối chiếu SHA-256 trước cài:

```text
python -m venv .venv
.venv\Scripts\python -B -m pip install --no-index --no-deps docs/goi-gui-engine/sdk-2.2.0/kho_tri_thuc_sdk-2.2.0-py3-none-any.whl
.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don
.venv\Scripts\python -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp
.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py
```

Linux thay `.venv\Scripts\python` bằng `.venv/bin/python`. Công cụ pytest là dependency kiểm thử, không đóng trong gói runtime. Dùng `-B` hoặc `PYTHONDONTWRITEBYTECODE=1` để không tạo bytecode trong gói. Kiểm độc lập quét AST (cả lazy import; từ chối loader động), cây tệp, rồi nạp SDK theo đường package chính xác trong tiến trình `-I -B -S` không site-packages/PYTHONPATH/Core/shim, chạy DEMO bằng CoreGia.

Fixture nhỏ `demo/hoa-don-DEMO.xml` hoàn toàn giả: hóa đơn `0000123`, ngày `2026-10-30`, tiền hàng 1000000 VND, thuế 100000 VND, tổng 1100000 VND. Tên/mã hàng mang nhãn DEMO; không dùng hồ sơ thật.

## Phạm vi bàn giao

Đăng ký `hoa_don.doc_xml@2`, `hoa_don.doc_zip@1`, `hoa_don.bang_ke_xlsx@1`, `hoa_don.dung_pdf@1`. Lead/Core quản lý phiên bản và chuyển quy trình XML `@1` sang `@2`; giữ bản cũ tại `ma-nguon/`. HD-7 bổ sung XLSX; DL-4 thêm bản xem PDF theo yêu cầu. Portal/Cloud/tải cổng thuế vẫn ngoài phạm vi engine. Không sửa hoặc lưu trữ lại mã tham chiếu. Đã kiểm bằng Core giả (CoreGia); bằng chứng kiểm Windows trong VIEC/CHANGELOG, chưa suy thành Linux hoặc nghiệm thu Core thật.

DEMO ZIP `demo/goi-hon-hop-DEMO.zip` gồm 6 entry theo thứ tự central directory: XML tốt, thư mục, XML hỏng, PDF, hai XML trùng tên (một bản trùng bytes XML đầu, một bản khác số hóa đơn). Báo cáo giữ 5 tệp/1 thư mục, 3 đọc được/1 lỗi/1 chưa hỗ trợ/1 trùng nội dung; `da_doc_het=false`, `can_kiem_tra=true`. `tests/test_hd_6.py` đối chiếu toàn JSON với oracle literal tự dựng từ XML DEMO, không lấy kết quả parser làm đáp án; kiểm hai đường SDK bộ nhớ/HTTP, ACK, hủy, lease, upload, canary và API riêng zipfile.

Bộ DEMO HD-3 có ba ca trong `chay_thu_demo`: `hoa-don-DEMO.xml` (1000000 VND + 100000 VND = 1100000 VND), `hoa-don-le-DEMO.xml` (1000000.123456 VND + 100000.012345 VND = 1100000.135801 VND), `hoa-don-thieu-DEMO.xml` (thiếu ký hiệu/tổng, MST mua rỗng → null/cảnh báo). Công ty DEMO Ánh Dương là nhãn mô tả, không thêm trường Ten ngoài allowlist. Cả ba đọc kỹ thuật thành công nhưng cần kiểm tra vì context=None; TToan ngoài semantic envelope V1 vẫn giữ issue. Oracle literal và pin bytes mới nằm ngoài gói ở `tests/demo/`; pytest kiểm đầy đủ trường/JSON qua CoreGia.doc_tep. Ca âm và 1.000/1.001 dòng ở pytest; tệp lớn chỉ sinh trong DEMO tạm. Không xác nhận golden cũ khi thiếu bytes fixture gốc.

## Kiểm cài sạch HD-4

Tại gốc repo chạy `e_hoa_don\tests\KIEM-MAY-SACH.cmd` trên Windows, hoặc `sh e_hoa_don/tests/kiem_may_sach.sh` trên Linux. Kịch bản đối chiếu SHA wheel SDK, cài offline vào venv mới và sao chép gói cùng bộ kiểm ra vị trí DEMO riêng. Windows giữ thư mục DEMO tạm trong `.venv/` của workspace; Linux dùng thư mục tạm hệ thống. Kiểm cấu hình thiếu, XML và nhập độc lập bằng CoreGia. Không tự chuyển quy trình `@1` sang `@2`; lead/Core giữ bản cũ và quản lý việc chuyển. Trạng thái HOLD và `canh_bao` là lý do cần kiểm tra, không phải xác nhận nghiệp vụ.


## Bảng kê XLSX — HD-7

`hoa_don.bang_ke_xlsx@1` nhận `truong` từ bước `doc_xml@2` hoặc `doc_zip@1`, đọc tệp JSON trong `chi_tiet_nguon` bằng cổng SDK. Kiểm schema phiên bản 1, nguồn/phiên bản/băm/binding tệp/ordinal và số đếm; không parse XML lại. Trả 11 trường §2.5, bao gồm `bang_ke` (tham chiếu XLSX upload thành công), `chi_tiet_nguon` giữ nguyên, số đếm/cảnh báo/băm JSON thực. Chưa upload được hoặc mất lease/hủy thì không XONG.

XLSX có hai sheet `Hoa don`, `Kiem ke tep`, inline string/format text `@`, style/width/freeze header. Giữ mọi entry, lỗi, thư mục và trùng. Số hóa đơn/MST giữ chuỗi; ngày hiển thị dd/mm/yyyy. Tiền exact giữ số 0 thập phân, kể cả ngoài 18/6 lấy từ DTO với cảnh báo, luôn kèm currency; thiếu/sai/mơ hồ để trống. Không công thức/tổng/hyperlink; text bắt đầu = + - @ giữ literal. Không xác nhận đủ hóa đơn trong kỳ, thuế hoặc ghi nhận nghiệp vụ.

Trần: JSON 20 MiB (20.971.520 byte; metadata và bytes thực), 1.000 dòng hóa đơn/1.000 entry gồm thư mục, 16.000 ký tự/cell, XLSX 32 MiB, 600 giây; vượt trả `HD_BANG_KE_VUOT_GIOI_HAN`, không upload phần cắt. Vì báo cáo JSON đầu ra của bước đọc có thể tới 32 MiB, báo cáo trên 20 MiB chưa thể đưa vào bước bảng kê qua kênh SDK hiện tại. Xử lý và upload bytes hoàn toàn RAM, không JSON/XLSX/cấu hình/sổ/cache trên máy, không cần ngăn/màn riêng.

SDK 2.2.0 chưa cấp fixture tệp lồng trong `truong`: năm Chạy thử DEMO đang khai phủ XML/ZIP và bản xem PDF DL-4. XLSX kiểm qua pytest với CoreGia.them_tep và kết quả đọc thật; không ID giả. Đã kiểm bằng Core giả (CoreGia); chưa kiểm Core thật, quyền kho tệp hoặc Excel app; chưa chạy Linux. Nguồn/quyền CD-096 A1, SHA thực và khác biệt cột tại NGUON.md HD-7.

K? t? kh?ng h?p l? trong XML c?a XLSX ???c m? h?a d?ng `_xHHHH_`: Excel gi?i m?; b? ??c kh?c c? th? th?y nguy?n chu?i. Tr?n 16.000 k? t? t?nh tr?n chu?i g?c tr??c m? h?a.

## Dựng PDF — DL-4

`hoa_don.dung_pdf@1` nhận `tep`, trả trực tiếp `{"loai":"tep","tep":…}` sau khi `viec.tai_tep_ra` thành công. Không có tham số hoặc cấu hình; chỉ dựng khi năng lực này được gọi, không dựng trong ba năng lực đọc/bảng kê cũ. XML trả một PDF `<mẫu số><ký hiệu>-<số>.pdf`; ZIP trả `ban-xem-hoa-don.zip` gồm một PDF cho mỗi XML dựng được và `danh-sach.json`.

MIME XML như `doc_xml@2` (`application/xml`, `text/xml`); MIME ZIP như `doc_zip@1` (`application/zip`, `application/x-zip-compressed`). Phiếu khai trần chung 20 MiB cho hợp hai loại; engine kiểm riêng XML 16 MiB, ZIP 20 MiB bằng bytes thực, kể cả luồng khối ngắn. Giữ các trần ZIP: 1.000 entry kể cả thư mục, 16 MiB/entry, tổng giải nén 128 MiB, tỉ lệ 1.000:1, 1.000 dòng/XML; 600 giây và kiểm hủy xuyên suốt. Không giải nén ra đĩa.

Bản A4 có dải **“BẢN DỰNG TỪ XML — KHÔNG CÓ GIÁ TRỊ PHÁP LÝ”** trên mọi trang, thông tin hóa đơn, bên bán/mua, bảy cột hàng hóa, tổng/đơn vị tiền/tiền bằng chữ, mã tra cứu và mã CQT khi có. Lặp tiêu đề bảng khi sang trang, tiếp dòng dài không cắt nội dung; số trang và SHA-256 XML nguyên byte ở chân mỗi trang. Không chữ ký số, logo hay mẫu nhà cung cấp. Cùng XML cho cùng byte PDF; ZIP cũng tất định, thời gian entry cố định 1980-01-01. Không đọc đồng hồ hoặc ghi CreationDate/ModDate.

Tái dùng gate và bộ đọc `hoa_don_xml`/`doc`; lấy **lexeme** của field DTO cho cả số lượng/đơn giá/tổng, không đổi Decimal sang float, làm tròn hoặc tính lại tổng. Từ 1.1.1 (DL-Q24), PDF hiện số như `1.000.000,123456` và ngày ISO hợp lệ (có thể kèm giờ) như `30/10/2026`. Bản 1.2.0 sửa số 0 thừa ở phần nguyên: bỏ trước khi chia nhóm hàng nghìn, giữ một số 0 nếu phần nguyên bằng 0, giữ dấu âm và mọi chữ số thập phân. Chuỗi sai giữ nguyên; số hóa đơn/MST/ký hiệu/mẫu số/thuế suất không định dạng lại. Thao tác dựng PDF không thay DTO/JSON/bảng kê/XML; quy tắc tiền trường SDK TT78 ở trên áp dụng riêng khi đọc. Field thiếu/trùng/mixed content và cha trùng để trống. Nhánh lấy trường bản xem dùng chính cây đã được parser đọc một lần và `_field`; không thay semantic envelope hay đầu ra đọc DEMO cũ. Bổ sung đúng các đường dẫn tường minh: `NDHDon/{NBan,NMua}/{Ten,DChi}`, `NDHDon/TToan/TgTTTBChu`, `TTChung/{MTCuu,MaTraCuu}`, `HDon/MCCQT`. Đây vẫn là phạm vi profile strict hiện có, không suy diễn trường khác.

Bộ ghi `pdf_toi_thieu.py` chỉ stdlib: PDF 1.7, TrueType đầy đủ nhúng dưới Type0/CIDFontType2 Identity-H, CIDToGIDMap, ToUnicode UTF-16, cmap 4/12, độ rộng từ hmtx, zlib, xref/trailer tính bằng offset byte. Noto Sans Regular/Bold 2.008 và SIL OFL 1.1 đóng trong `e_hoa_don/phong/`, tổng hai phông 1.144.948 byte (< 2 MiB); URL/commit/SHA ở NGUON. Runtime không thêm dependency hoặc `wheels/`, không dùng phông hệ điều hành. Ký tự ngoài phông bị từ chối bằng `HD_PDF_KY_TU_CHUA_HO_TRO`, không thay bằng ô vuông.

Tên PDF chỉ dùng ASCII chữ/số/`_-`, chặn tên thiết bị Windows; trùng tên thêm `-2`, `-3` theo thứ tự nguồn. Tên dài hơn 150 ký tự rút riêng tên tệp bằng hậu tố SHA-256, nội dung trong PDF vẫn nguyên nguồn. JSON phiên bản 1 có `bam_zip` và `danh_sach_tep[]`: `thu_tu`, `tep_nguon`, `bam_xml` (SHA-256 bytes đọc đủ/CRC đúng; null nếu lỗi đọc), `ten_pdf`, `trang_thai` (`dung_duoc`/`loi_doc`), `ma_loi`. Giữ từng entry, cả bản trùng, thư mục, tên không an toàn và định dạng chưa hỗ trợ. XML hỏng không làm dừng tệp tốt; gói không có PDF vẫn trả đầy đủ kiểm kê lỗi. `XONG` nghĩa là đã trả bản xem/kiểm kê, không xác nhận mọi tệp đã dựng được.

Trần vận hành DL-4: 16.000 ký tự/trường trình bày, 500 trang/PDF, 32 MiB/PDF hoặc ZIP đầu ra, tổng PDF chưa nén trong ZIP 128 MiB. Vượt trần từ chối toàn việc bằng `HD_PDF_VUOT_GIOI_HAN`, không upload tập con; trần nguồn giữ mã lỗi XML/ZIP cũ. Các trần này chưa hiệu chỉnh bằng corpus thật. Tất cả xử lý/upload trong RAM, không cấu hình/sổ/cache dữ liệu hoặc tệp tạm bền trên máy.

Mẫu mới dùng nguyên `demo/hoa-don-DEMO.xml` (các trường tên/địa chỉ/tiền bằng chữ vắng nên để trống). Bản PDF và PNG trang 1 để lead xem nằm ở `e_hoa_don/docs/anh-dl-4/`, ngoài gói runtime. Test kiểm xref/Length/trailer, giải nén ToUnicode độc lập và trích chữ tiếng Việt bằng PDFium nếu có (pdfminer là nhánh dự phòng), không thêm các công cụ này vào runtime. Đã kiểm bằng Core giả (CoreGia).
