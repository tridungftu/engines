# Đối chiếu bản ký — MAN, phiên bản 0.10.0 chưa phát hành

Core cấp SDK >=2.7.0 <3.0.0 khi chạy; lát MAN kiểm trên SDK 2.8.0. Dependency Pillow giữ nguyên phiên bản/băm,
Core cài offline từ `requirements.lock` và `wheels/`; SDK không nằm trong lock.
Kiểm SDK25 bằng Python 3.13, SDK 2.5.0 và Core giả (CoreGia); chưa nối Core thật.

Các mục DC/SDK25 bên dưới giữ lịch sử triển khai. Hợp đồng màn hiện hành
ở mục **Màn quản trị trên Core — MAN** cuối tài liệu.

## Học lỗi OCR có duyệt — DC-11

Lõi học chỉ kiểm qua CoreGia/NganBoNho; chưa đăng ký thao tác quản trị
SDK. Chỉ cặp vô danh được chứng minh không đổi nghĩa theo Q14 và xác
nhận `loi_ocr` trong hồ sơ đã ghim mới được đếm. Ngưỡng `hoc_loi_ocr`
phải đã đo/duyệt, không mặc định. Đủ ngưỡng chỉ đề xuất; Admin qua cửa
chung, CAS và một lô chốt đề xuất/nhật ký/bộ phiên bản mới trong ngăn.
Đề xuất chưa duyệt không ảnh hưởng máy; snapshot cũ giữ nguyên.

`ui/loi_ocr.js` chỉ đọc/phân trang trong pháp nhân Core cấp, không nút
duyệt hoặc ghi kho. Q14 nguồn thật, ngưỡng đo thật và C-DC-03 quyền/xác
nhận/thao tác quản trị vẫn **bắt buộc trước vận hành thật**. Hợp đồng,
trần và phần chưa kiểm: `../../docs/DC-11-CONG-CORE.md`. Đã kiểm bằng
Core giả (CoreGia), chỉ DEMO, 0 Cloud; chưa nghiệm thu Core thật.

## Màn và xác nhận — DC-10

Hai màn `ui/cau_hinh.js`, `ui/ket_qua.js` dùng `KttCore.engine("e_doi_chieu")`,
nạp như màn module. Khai màn/quyền đề nghị tại `../../LUU-TRU/MAN/KHAI-SDK-2.1.json` (lưu trữ MAN);
không thêm khóa UI chưa được SDK hỗ trợ vào manifest 2.0. Cấu hình lưu
qua schema/CAS, xung đột khóa lưu tới khi tải lại. Bảy trường bộ kiểm
đã ghim được giữ nguyên, không hiển thị mã/băm/phiên bản trong form giới
hạn. Bộ/ngưỡng chưa duyệt không được tự tạo. Kết quả có hai cột, nguyên
văn/ảnh qua Core, bộ lọc, nhiễu ẩn mặc định và phần chưa kiểm rõ ràng.

Adapter `xac_nhan.py` chỉ hoạt động khi host cấp cổng C-DC-03 tin cậy;
không đăng ký năng lực hoặc endpoint giả. Bốn lựa chọn, nội dung/lý do
bắt buộc, người/giờ/quyền từ Core, chỉ thêm nhật ký + CAS phiên bản lượt
trong một lô, chống trùng theo mã yêu cầu. Q03 cần hai người khác nhau
và người duyệt có thẩm quyền cho thay đổi Nghiêm trọng đã thống nhất.
Không sửa kết quả máy; mọi xác nhận mâu thuẫn hoặc Bản ký sai giữ điều
kiện chặn. Module/Core tính lại hiệu lực qua C-DC-04; engine chỉ gửi yêu
cầu qua cổng được cấp, không tự phát event/mở chặn hoặc gửi người dùng.

**Chưa tích hợp thật C-DC-01/03/04**: UI không có nút lưu xác nhận khi
thiếu cổng/quyền. Hợp đồng adapter, cách nạp, yêu cầu ACL/chỉ-thêm/bền,
quy trình module và phần chưa kiểm tại `../../docs/DC-10-CONG-CORE.md`.
Ngăn thật luôn `viec.ngan` SDK 2.2; hai mẫu NGAN-0 chép nguyên theo lead
nằm riêng `tham_chieu_ngan_0/`, chỉ dùng test so băm/hợp đồng RAM. Không
thay bản lưu trữ DC-S22 và không import mẫu vào runtime. Migration 002
thêm ba cột, phiên bản dữ liệu 2; chỉ soạn, chưa chạy CSDL/Core thật.

Đã kiểm bằng Core giả (CoreGia), NganBoNho và Node với KttCore/DOM giả,
chỉ DEMO, 0 Cloud. RAM không chứng minh nhật ký đã bền; chưa kiểm Linux,
trình duyệt Core, CSP/quyền/đồng hồ thật và hiệu lực module.

```powershell
node --test e_doi_chieu/tests/ui/dc10.test.mjs
```

## Ngăn và cấu hình — DC-S22

Gói dùng trực tiếp SDK 2.5.0. Mọi bảng pháp nhân đi qua `viec.ngan`;
Core lấy pháp nhân từ việc, không nhận `phap_nhan_id` trong khóa/lọc.
Bốn bảng khai trong `engine.json`, SQL chỉ tạo bảng tại `eng_e_doi_chieu`;
`sql/kiem_ke.json` ghi bytes/SHA-256 của mọi tệp gói trừ chính kiểm kê.
Không đặt TTL cho lượt/xác nhận và không xóa; lỗi/hủy nhường trạng thái
`can_thu_lai` bằng CAS. Cột số của ngăn được SDK trả thành chuỗi; hạn
chiếm được chuyển thành số trước khi so thời gian.

Cấu hình là bản chụp `viec.cau_hinh`, đã kiểm schema/điền mặc định bởi
Core. Cho phép chưa cấu hình lúc khởi động; việc cần cấu hình thiếu một
trong bảy trường mã/phiên bản bắt buộc vẫn trả `CHUA_CAU_HINH`. Không có
bảng `cau_hinh`, đệm cấu hình hay tệp cấu hình trên máy engine.
`phong_bi` chỉ giữ chuỗi JSON nhỏ ≤64 KiB vì SDK 2.5.0 chưa có cột `json`;
snapshot/toàn văn/ảnh giữ tại kho tệp Core. Các bản `ngan.py`, `cau_hinh.py`
và `KHAI-SDK-2.1.json` đã chuyển nguyên bytes vào `../../LUU-TRU/DC-S22/`.

Khuôn DC-6 gắn `$comment` theo loại chung §8: `ma_diem/nhan/ly_do` là
metadata của phân loại, `trai/phai` là citation. Cách gắn này khớp profile
DC-6 của AI-12; hậu kiểm Đối chiếu vẫn kiểm riêng offset/map nguồn và
sàn mức. Đã kiểm bằng Core giả (CoreGia), gồm handler Hỏi AI từ main với
provider Local giả; 0 Cloud, chưa chứng nhận chất lượng model/Core thật.

Ghi chú lịch sử SDK25: chưa hỗ trợ cột `json` và cấu hình riêng từng ví dụ CLI.
MAN đã khai cửa màn quản trị chính thức, xem mục MAN bên dưới. DEMO hiện chỉ đọc Word nên không cần cấu
hình. Bản khai cũ giữ lịch sử; DC-10 phía trên đã có hai màn, màn danh
mục OCR còn DC-11. Quyền tệp con/provenance OCR vùng, xác nhận chỉ-thêm
và mapping chặn hiệu lực tiếp tục cần Core.

Kiểm bằng `.venv/Scripts/python` mới, wheel nội bộ 2.5.0 cài
`--no-index --no-deps`, SHA đối chiếu `SHA256SUMS.txt`. Dependency ghim
trong `requirements.lock`; test ghim riêng `../../tests/requirements.lock`.
SDK25 dùng `.venv` có sẵn của worktree. Đã cài/kiểm runtime trong venv
sạch không dùng `system-site-packages`; pytest/UI dùng môi trường phát triển
đã được lead cấp. Chưa chạy Linux hoặc Core thật.

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PYTHONUTF8='1'
.venv/Scripts/python -m kho_tri_thuc_sdk.thu e_doi_chieu/goi/e_doi_chieu
.venv/Scripts/python -m pytest e_doi_chieu/tests -q --basetemp=.pytest-tmp
.venv/Scripts/python e_doi_chieu/tests/kiem_doc_lap.py
```

Sau khi chủ động sửa tệp gói: chạy `e_doi_chieu/tests/cap_nhat_kiem_ke.py`
để cập nhật bảng SHA LF hiện hành trong NGUON và kiểm kê bytes thật, rồi
chạy lại kiểm. Các báo cáo lát cũ bên dưới là lịch sử; mô tả cổng RAM/SDK
2.0 và nợ C-DC-07 được thay bởi phần DC-S22 này.

## Lệch dấu và trang OCR kém — DC-7

Không thêm capability hoặc đổi loại/schema/API. `so_van_ban` giữ bản DC-5
và thêm snapshot DC-7 thống kê trang; hậu kiểm AI giữ bản DC-6 trước khi
Python DC-7 xét nhiễu. Mỗi bước có chỉ mục Ngan/CAS riêng, chống trùng và
tham chiếu `ho_so_truoc_dc7` để đọc lại bản đầu vào. Không có từ điển mặc
định trong gói; chưa cần tra từ ở bước so hoặc khi chỉ còn điểm cứng.

Nguồn nhóm lệch dấu là edit script đã kiểm tái dựng. Tra cả token đầy đủ
quanh vị trí sửa, chuẩn NFC/casefold, từ/âm tiết và chứng nhận cặp vô nghĩa
cụ thể. Vắng mục trong từ điển hữu hạn luôn là **chưa biết**, giữ Cần xem
kể cả AI/OCR đồng ý. Cả sáu cặp thuê/thuế, lãi/lại, phạt/phát, bán/bàn,
không/khống, hạn/hàn được bảo vệ khỏi việc khai thành cặp vô nghĩa.

Bộ quy tắc ghim có thể khai phần mở `lech_dau`:

```json
{"phien_ban": 1,
 "tu_dien": {"tep": "<đối tượng tệp Core>", "bam": "<SHA-256 bytes>", "phien_ban": "<phiên bản bộ>"},
 "nguong_ocr_kem": null}
```

Đây là minh họa, không phải fixture chạy được. Tệp từ điển JSON có
`phien_ban=1`, `ma`, `phien_ban_bo`, `nguon`, `giay_phep`, `pham_vi`,
`am_tiet_co_nghia`, `tu_co_nghia`, `cap_vo_nghia_co_can_cu` (mỗi cặp có
`word`, `ocr`, `can_cu`). Ref/phien_ban phải khớp nội dung; mã/băm phải
khớp cấu hình đã ghim trong ngăn. Không dùng cờ `da_duyet` của caller.
Thiếu bộ/tệp/quyền khi cần tra → `DC_THIEU_TU_DIEN`; sai ghim/nguồn →
`DC_SAI_NGUON`. **DC-Q14 chưa có nguồn thật**; fixture ở `tests/fixtures`
chỉ DEMO, không được tự nạp vào việc thật hoặc coi là bộ tiếng Việt đủ.

Từ OCR vô nghĩa phải có chứng nhận cụ thể trong bộ, bản Word có nghĩa
và không thuộc vùng bảo vệ mới được Python xếp nhiễu. Cặp có nghĩa cần
đề nghị `nhieu_ocr` Local đã qua hậu kiểm DC-6 **và** OCR lại đọc đúng
toàn cụm Word, đúng điểm/băm bản ký/phiên bản/trang/hộp/offset/hệ tọa độ/
băm ảnh. Hộp khối không khớp đúng cụm không đủ chứng minh OCR từ. Nhiều
kết quả OCR phải cùng khớp, không chọn kết quả thuận lợi. Thiếu/rỗng/khác
kết quả, thiếu phiên bản, mất tệp/quyền OCR lại hoặc AI chưa chắc đều
giữ Cần xem. Ảnh cắt do nguồn cấp được kiểm quyền/byte/băm/pixel và giữ
để xem; chưa có ảnh cắt thì giữ null cùng ảnh trang, không bịa hộp Word.
Cờ nghi ngờ ABBYY chỉ là bằng chứng phụ. Điểm cứng và điểm AI đã nâng
Nghiêm trọng không được hạ hoặc xóa.

`doi_chieu_ocr_vung` trong **ngữ cảnh Core**, không phải phong bì caller,
là adapter đề nghị C-DC-05. CoreGia giả lập manifest gồm phiên bản/mã
cặp/băm và phiên bản bản ký, danh sách ref JSON + nguồn/phiên bản OCR,
`nang_luc=ocr.trich_vung@1`, `ma_ket_qua` nguồn. Nội dung từng ref có
định danh nguồn/điểm/vùng nói trên, `van_ban` và tùy chọn `anh_cat`.
Core phải chứng thực bước tạo kết quả và quyền, điều phối OCR thứ hai;
engine không gọi OCR/Tesseract/Hot Folder. **Chưa có contract SDK thật**:
không có manifest Core thì cặp có nghĩa luôn giữ Cần xem, dù caller đưa
tệp tự khai có nội dung đúng. Băm hoặc tên nguồn không tự tạo provenance.
AI-12 cùng annotation DC-S22 đã xử lý C-DC-07 ở CoreGia; chất lượng
Local AI và tích hợp nguồn thật vẫn cần nghiệm thu riêng.

Mẫu số là token trên nguyên văn OCR **từng trang**: tách bằng khoảng
trắng, bỏ dấu câu ở hai mép, giữ dấu câu bên trong (1.000.000 là một
token), token phải chứa chữ/số; không đếm trùng nút khối/dòng/từ. Tử số
là số token OCR phân biệt giao các thao tác chỉ lệch dấu, gồm cả điểm
cứng; nhiều edit trong cùng token chỉ tính một. Lưu cả phân số và tỷ lệ;
0 từ → tỷ lệ null, chưa kiểm. Không lấy số điểm hoặc số từ Word làm mẫu số.

Ngưỡng mặc định null, thiếu thì `so_trang_ocr_kem=null`, chưa kiểm và
không kết luận trang tốt. Chỉ bộ ghim mới được cấp ngưỡng đã đo dạng
`{ty_le: 0..1, phien_ban, nguon_do}`; các số trong test là DEMO, **không
là ngưỡng vận hành DC-Q15**. Vượt nghiêm ngặt mới đánh dấu OCR kém,
giữ ảnh trang, nhóm mã nhiễu và **riêng mọi mã Nghiêm trọng**. Mọi điểm,
nguyên văn, edit script và nhật ký DC-5 vẫn giữ trong snapshot.

`muc_san=can_xem` của ứng viên là mức tạm DC-5, được giữ nguyên để kiểm
toán. Chỉ Python DC-7 có thể xếp ứng viên đó thành `muc=nhieu_ocr` sau
kiểm trên; validator DC-5 không bị nới. Bước DC-9 cần dùng
`lech_dau.kiem_bat_bien(out,goc,viec=...,doc=...)`, đọc `goc` độc lập từ
`ho_so_truoc_dc7`/chỉ mục Ngan; validator tính lại bằng từ điển và manifest
Core thay vì tin chứng nhận/boolean trong output. Chưa đủ nguồn kiểm lại
thì không được công bố kết luận sạch. `da_kiem_du=false`, `ket_luan=null`
và `de_nghi_chan=true` vẫn giữ tới DC-9.

Đã kiểm bằng Core giả (CoreGia), chỉ DEMO, 0 Cloud; chưa kiểm Core thật,
Linux, từ điển/OCR/model thật. Không cấu hình/sổ/đệm bền hoặc tệp tạm;
chỉ Ngan và kho tệp Core. Kết quả và số đo tại `docs/VIEC.md` của engine.

## Chuẩn bị và hậu kiểm Local AI — DC-6

Core điều phối `ho_so_doi_chieu → doi_chieu.chuan_bi_ai@1 → yeu_cau_ai →
ai.hoi_theo_yeu_cau@1 → tra_loi_ai → doi_chieu.phan_loai_diem_lech@1 →
ho_so_doi_chieu`. Engine Đối chiếu không gọi Hỏi AI, Local, Cloud hoặc OCR.
Hai năng lực mới dùng đúng API v1 và ba schema chung hiện có.

Chuẩn bị chỉ nhận snapshot `da_so` đã áp DC-5-2 hoặc `da_quet_anh` có
tiền nhiệm DC-5. Bản DC-5 phải khớp chỉ mục Ngan trong đúng pháp nhân;
mọi tệp mở lại qua Core, kiểm bytes/băm/nguyên văn/edit script. Core phải
cấp `ngu_canh.module`, `phap_nhan_id` tin cậy và quyền đọc tệp con xuyên
bước. Băm hoặc module do caller khai không cấp quyền.

Tham số bắt buộc nghiệp vụ: `module`, `ma_prompt`, `phien_ban_prompt`,
`prompt`; `model_uu_tien` tùy chọn, chỉ là ưu tiên Local. Không có prompt
mặc định. Thiếu/rỗng → `THIEU_PROMPT`; thiếu cấu hình việc → `CHUA_CAU_HINH`.
Manifest giữ engine kiểm bắt buộc và ghi rõ trên nhãn/mô tả để bảo toàn
hành vi DC-6. SDK 2.5.0 có `ma_loi_khi_thieu`; lát này không đổi ô bước. Mã module/
prompt ≤200, phiên bản ≤100, prompt module ≤16.000 ký tự. Nội dung module
giữ nguyên, nối thêm chỉ dẫn cố định về dữ liệu nguồn/khuôn/offset.

Chỉ các điểm `cho_phan_loai=true` được giao AI. `tai_lieu` chứa ngữ cảnh
nguyên văn trọn đoạn/dòng/ô chứa điểm, có mã điểm và nhãn TRÁI (`word`)/
PHẢI (`ban_ky`). Không rút ngắn ngữ cảnh để vừa trần. `khuon_tra_loi`
đòi `{diem:[{ma_diem,nhan,ly_do,trai,phai}]}`; hai phía có câu/offset
Unicode code point nửa mở trong **toàn chuỗi tai_lieu**. Phía không có
nguồn dùng null và không thể tạo kết luận có căn cứ hai phía. Model
không được thêm nguồn, quyền, nguyên văn thay thế hoặc `muc_san`.

Snapshot `cho_ai` giữ yêu cầu chính xác, bộ, phạm vi Core, danh sách điểm,
bản đồ AI→nguồn và tham chiếu snapshot gốc trong kho tệp Core. Phần
`chuyen_tiep.doi_chieu` chỉ có mã cặp, phiên bản, tham chiếu tệp và băm
hồ sơ/bộ/nguồn/ngữ cảnh/prompt/khuôn; DEMO kể cả 100 điểm vẫn ≤4 KiB.
Hỏi AI phải chép nguyên `chuyen_tiep`, không gửi phần này cho model.
`bam_dau_vao` là SHA-256 JSON chuẩn hóa **toàn phong bì yêu cầu**, theo
AI-2; không thay bằng băm văn bản. JSON: UTF-8, `ensure_ascii=False`,
`sort_keys=True`, `separators=(",",":")`, `allow_nan=False`.

Hậu kiểm đọc lại bản ghim Ngan/tệp Core và snapshot DC-5 độc lập, dựng
lại đúng yêu cầu và kiểm `kiem_bat_bien(out,goc)`. Sai cặp/nguồn/băm/
chuyển tiếp/prompt/phiên bản → `DC_SAI_NGUON`; Cloud → `DC_CHI_LOCAL`;
sai khuôn hoặc thiếu/thừa/trùng mã → `DC_AI_SAI_KHUON`. Trích dẫn phải
thuộc đúng block AI, đúng phía/điểm, khớp nguyên văn nguồn và phủ vị trí
lệch. Trích bịa, offset sai, không chắc hoặc `khong_thay_can_cu` giữ
Cần xem. Nghiêm trọng chỉ được nâng khi có căn cứ; điểm Python đã chốt
giữ nguyên. Đề nghị hình thức/nhiễu lưu ở `ai.ket_qua` với `cho_dc7`,
chưa hạ sàn `can_xem`; DC-7 còn phải kiểm đủ bằng chứng từ điển/OCR lại.

Trần một lượt: 100 điểm, ngữ cảnh 500.000 ký tự, khuôn 32 KiB, chuyển
tiếp 64 KiB; vượt → `DC_QUA_NGAN_SACH_AI`, không cắt hoặc tự chia lượt.
Không có ứng viên: Core bỏ qua AI/chọn chuỗi không AI; gọi nhầm chuẩn bị
→ `DC_KHONG_CAN_AI`, không dựng phản hồi thành công giả. Nguồn đã nhận
nhưng chưa trả: tầng Hỏi AI sở hữu lượt báo `ChuaRo(ma_tuong_quan)`.

Giữ/chốt lượt bằng Ngan `lay_hoac_tao`/CAS; cùng yêu cầu hoặc phản hồi
giao lại dùng cùng tham chiếu đã ghim. ACK tệp/kết quả/kết thúc do SDK
gửi lại cùng khóa chống trùng. Toàn văn chỉ ở tệp Core/RAM, không có
kho/cấu hình/đệm bền trên engine. Ngăn Core giữ chỉ mục; mỗi việc vẫn
phải chứng thực lại quyền/nguồn, không suy quyền từ băm.

**Giới hạn tích hợp Hỏi AI-2:** test chạy handler thật với provider DEMO
không mạng cho thấy phép kiểm mọi lá `du_lieu` còn coi nhãn/lý do/ID/
offset là giá trị trích xuất. Có thể trả `khong_thay_can_cu` dù câu trích
đúng; DC-6 giữ bảo thủ. Lead Hỏi AI cần quy ước hậu kiểm metadata phân
loại trong khuôn đã có, không nhét metadata vào câu trích để qua kiểm.
Chưa kiểm model/Core thật, Linux hoặc bằng chứng OCR của DC-7.

Đã kiểm bằng Core giả (CoreGia); kết quả ba lệnh và phụ thuộc tích hợp
ghi tại `../../docs/VIEC.md`. Phần DC-8 bên dưới giữ phạm vi thử nghiệm.

## Phát hiện vùng nghi sửa tay — DC-8

DC-8 thêm `doi_chieu.phat_hien_sua_tay@1`: `ho_so_doi_chieu` → cùng loại,
quét ảnh qua SDK, phát hiện ứng viên gạch/chèn, tải PNG vùng có ngữ cảnh và
snapshot lên Core. Cần Pillow 12.3.0 theo `requirements.lock`, cấu hình
`phuong_phap_detector=net_de_vung_chu`, `phien_ban_detector=DC-8.1-thu-nghiem`
trong cấu hình Core; Core cấp metadata ảnh tin cậy. Không đọc máy hoặc gọi AI/OCR.

Phương pháp **chỉ thử nghiệm**: DEMO 12 ca có 3 TP/0 FP/3 FN, recall 50%.
Đã quét pixel vẫn giữ `sua_tay=chua_kiem`, `da_kiem_du=false`, đề nghị chặn;
không kết luận sạch. Vùng ký/dấu chưa đủ căn cứ hoặc chồng nội dung được giữ
để xem, tách nguồn `metadata_can_xem` khỏi phát hiện pixel. Local vision
chưa đo. Quy ước nguồn/biến đổi, đầu ra và số đo tại
`../../docs/DC-8-KHAO-SAT.md`, `DC-8-SO-DO-DEMO.json`. Các mục DC-3/DC-4 dưới
đây ghi phạm vi từng bước trước đó, không phải kết luận cuối hồ sơ.

`doi_chieu.doc_docx@1` nhận DOCX qua `viec.mo_tep`, kiểm bản đã chốt và
trả `van_ban_tai_lieu`. Đọc trong RAM bằng SDK và thư viện chuẩn, không
OCR/AI/Cloud, không chương trình ngoài. `doi_chieu.nhan_cap@1` nhận JSON cặp,
kiểm nguồn và chuẩn hóa có dấu vết. `doi_chieu.so_van_ban@1` so toàn văn,
căn cấu trúc và áp sàn quy tắc Python; kết luận toàn tuyến còn ở các lát sau.

## Quy tắc cứng và tiền bằng chữ — DC-5

Handler vẫn nhận hồ sơ `da_nhan`, trả hồ sơ `da_so`, không thêm năng lực
hay sửa hợp đồng API/schema chung. `quy_tac.py` dùng kiểm nguồn/căn/so của
DC-4, chốt snapshot một lần bằng cùng cơ chế Ngan/CAS/chủ lượt/hạn chiếm;
khóa chống trùng có thêm `DC-5-1`. Không sửa `so_chu.py`/`can_chinh.py`
hoặc phần ảnh DC-8. Snapshot đã áp quy tắc không được áp lại để reset mức.

Các quy tắc bắt buộc luôn bật: `DC_CHU_SO`, `DC_NGAY_THOI_HAN`,
`DC_TIEN_TY_LE`, `DC_TIEN_CHU`, `DC_DINH_DANH`, `DC_CAU_TRUC`,
`DC_PHU_DINH_BAT_BUOC`, `DC_OCR_NHAM`. Quét Python trên toàn văn NFC có
ánh xạ về nguồn, giữ cả đầu/chân trang, tab/ranh giới ô và nguyên văn;
không phụ thuộc vùng AI. Diff chỉ chứa một chữ vẫn xét từ/cụm đầy đủ.
Các lát chữ/ngắt dòng của Điều/Khoản thiếu/thừa/đảo giữ sàn cấu trúc.
0/O, 1/l, 5/S, 8/B không bị sửa ngầm, vẫn Nghiêm trọng và có ghi chú.
Lát được DC-4 coi tương đương chuẩn hóa vẫn kiểm lại trên bản chỉ NFC:
gạch/nháy/khoảng trắng không được che khác biệt số, mã hoặc vùng bảo vệ.

Phần tùy chọn `quy_tac_cung` của **bộ JSON đã được duyệt và ghim bytes**
có quy ước nội bộ dưới đây. Ví dụ DEMO, không phải bộ dùng trên hồ sơ thật:

```json
{
  "phien_ban": 1,
  "dinh_dang_so": [{"nghin": ".", "thap_phan": ","}],
  "don_vi_tien": {"VND": "VND", "đồng": "VND", "USD": "USD"},
  "dinh_dang_ngay": ["YYYY-MM-DD"],
  "vung_bao_ve": []
}
```

- `dinh_dang_so`: tối đa 10 quy ước. `nghin` nhận null/chấm/phẩy/khoảng
  trắng; `thap_phan` nhận null/chấm/phẩy, phải khác dấu nghìn. Nhiều quy
  ước đọc cùng chuỗi ra nhiều giá trị → mơ hồ. Thiếu quy ước chỉ đọc số
  nguyên không phân cách. Chỉ khác phân cách được coi hình thức khi bộ
  đọc được cùng giá trị và **cùng chuỗi chữ số, giữ mọi số 0 đầu**, ngoài
  vùng định danh. Không dùng giá trị Decimal để gộp hai MST/STK/mã khác.
- `don_vi_tien`: ánh xạ tên/đơn vị ghi rõ sang mã ba chữ hoa; không suy
  mã tiền từ dấu phân cách hoặc ký hiệu `$`. Ký hiệu chỉ đọc được khi bộ
  khai tường minh. Mã VND/USD… không được ánh xạ sang mã khác.
- `dinh_dang_ngay`: `YYYY-MM-DD`, `DD/MM/YYYY`, `MM/DD/YYYY`; chỉ xuất
  ngày ISO đã kiểm lịch. Nhiều cách đọc khác nhau, ngày sai hoặc thời hạn
  bằng lời chưa có parser giữ hạng mục chưa đủ kiểm; không tự đoán.
- Mỗi `vung_bao_ve` có `ben` (word/ban_ky), `loai`, `bat_dau`, `ket_thuc`,
  `nguyen_van`, `bam_van_ban` (SHA-256 UTF-8 nguyên văn). Phải khớp chính
  xác nguồn; sai → `DC_SAI_NGUON`. Các loại: `ben_ky`, `nguoi_dai_dien`,
  `chuc_vu`, `mst`, `stk`, `dia_chi`, `so_hop_dong`. Nhãn Python Việt/Anh
  cũng bảo vệ điểm lệch nhưng **không tự chứng nhận nhận diện đủ**. Muốn
  đánh dấu đủ vùng phải có metadata khớp nguồn cho mọi loại ở cả hai bản.
  Metadata thuộc bộ đã ghim, không nhận từ nội dung model.

Bộ DC-3 cũ thiếu phần trên vẫn áp tất cả quy tắc bắt buộc, giữ
`quy_tac_cung=chua_kiem`. Phần khai sai/null/khóa tắt hoặc hạ quy tắc bị
từ chối `DC_BO_QUY_TAC_KHONG_HOP_LE`. Không có bộ nới lỏng mặc định.

Kiểm tiền nội bộ bản ký: chỉ ghép duy nhất một cụm bằng số + đơn vị với
nhãn “Bằng chữ” trong cùng dòng/ô, giữ cả hai nguyên văn, offset, giá trị
và căn cứ. Ngữ pháp tiếng Việt hỗ trợ số nguyên từ 0 đến dưới 10^12,
nghìn/ngàn, tỷ/tỉ, linh/lẻ, mốt/tư/lăm ở vị trí hợp lệ, đơn vị/chẵn.
Số tiền hoặc tiền tệ trái nhau sau khi phân tích đủ → Nghiêm trọng, kể
cả nguyên văn hai bản giống nhau. Thiếu nhãn/cụm/đơn vị, nhiều số tiền,
ngữ pháp khác, tiền lẻ bằng chữ hoặc phần ngôn ngữ chưa hiểu → Cần xem,
`khop=null`, `da_kiem_du=false`. Không ghép qua dòng/ô, không diễn giải
viết tắt/OCR hoặc tự coi danh sách chưa nhận diện được là đã kiểm xong.

Tính số bằng Decimal hoặc int. Trong JSON snapshot, tiền luôn có
`{so, tien_te}`: `so` nguyên dùng int, phần thập phân dùng chuỗi chính xác
(ví dụ `"1000.25"`), không đi qua float. Ngày đã đọc dùng `YYYY-MM-DD`;
nguyên văn, mã và số 0 đầu giữ riêng nguyên vẹn.

Mỗi điểm có `muc_san`, `muc`, `quy_tac_trung`, `can_cu_quy_tac`,
`vung_bao_ve`. Phần còn chưa đủ căn cứ giữ `can_xem`; hạng mục cụ thể ở
`kiem_quy_tac`, số đếm giữ các Nghiêm trọng đã biết. `nhat_ky_quy_tac`
cùng băm ghim sàn/lịch sử; `kiem_bat_bien(snapshot, goc)` so với bản gốc
**đọc lại từ Core**, chặn tự băm lại, xóa điểm, thay căn cứ hoặc hạ mức.
`ap_muc_ai` chỉ nhận mã/mức/lý do, không nhận sàn/quy tắc, chặn mọi hạ
mức. Đây là cửa thuần cho DC-6; chưa thay hậu kiểm nguồn/trích dẫn Local
của DC-6/DC-7. DC-5 không gọi Local hoặc Cloud.

`ket_luan=null`, `da_kiem_du=false`, `de_nghi_chan=true` ở bước này vì
còn các hạng mục khác; không tự mở hiệu lực. Bộ DEMO chỉ kiểm hành vi đã
cài, không chứng minh tỷ lệ phát hiện trên tài liệu thực tế. Đã kiểm bằng
Core giả (CoreGia); chi tiết ma trận và giới hạn tại `docs/VIEC.md`.

## Đọc DOCX — DC-2

Đọc thân, đầu/chân trang, footnote/endnote, đoạn và bảng lồng; giữ ô trống,
gộp ngang/dọc. Quét sửa đổi/comment trong mọi phần XML Word, kể cả phần
phụ và thuộc tính: có thì `DC_WORD_CHUA_CHOT`, không Accept All. Vùng không
hỗ trợ hoặc hỏng trả `DC_WORD_KHONG_DOC_DUOC`, không trả văn bản thiếu.

Phạm vi hỗ trợ: WordprocessingML transitional, danh sách đánh số thông dụng
(decimal, decimalZero, letter, Roman, bullet). Chưa hỗ trợ Strict OOXML,
field động/kết quả field, hình/textbox, công thức, OLE/altChunk, danh sách
liên kết style/picture bullet và markup khác chưa hiểu; các vùng này bị
từ chối. Mọi quan hệ ngoài đều bị từ chối, kể cả hyperlink và template.

Trần cứng: DOCX 20 MiB; ZIP 2.000 mục/100 MiB giải nén, tỷ lệ nén ≤200;
XML mỗi phần 16 MiB, sâu ≤128, tổng ≤200.000 node; văn bản ≤500.000 ký tự;
JSON kết quả ≤20 MiB; bảng ≤256 cột/50.000 ô gốc, cây khối sâu ≤16.
Kiểm danh mục trước giải nén, kiểm bytes/EOF/CRC thật khi đọc XML.
Vượt trần trả `DC_QUA_GIOI_HAN`, không cắt nội dung.

Quy ước nguyên văn và vị trí (không chuẩn hóa NFC/strip ở bước đọc):

- Giữ nguyên chuỗi XML `w:t` đã giải mã, tab/ngắt dòng/gạch nối và nhãn
  đánh số nguồn. Các đoạn nối `\n`; bảng nối cột bằng ` | `, dòng bằng
  `\n`; ô phủ bởi ô gộp giữ chỗ trống, gốc ghi `gop_hang`/`gop_cot`.
- `khoi_docx` giữ thứ tự đoạn/bảng trong từng phần, gồm khối/ô lồng và
  offset `[bat_dau, ket_thuc)` theo Unicode code point trong đúng `van_ban`.
  Mỗi lát chuỗi bằng chính `van_ban` của khối/ô; offset không phải UTF-16/byte.
  Chỉ số `so_doan` chạy xuyên các phần; ngữ cảnh Điều/danh sách tách story.
- Thân trước, phần phụ theo tên OPC, từng chú thích theo thứ tự XML.
  `vung_docx` ghi phần/loại/ID chú thích, chỉ số khối bắt đầu và số khối;
  khối gốc ghi `phan`/`ma_chu_thich`, đoạn có tham chiếu ghi `chu_thich`.
  Đây là thứ tự tuần tự hóa ổn định, không phải vị trí trang vật lý.
- Chưa render Word: `so_trang=0`, `trang=[]`, cảnh báo chưa phân trang;
  không có trang/hộp giả. `bam_dau_vao` băm SHA-256 bytes DOCX thật.

SDK 2.5.0 cung cấp ngăn Core. Các màn trong bản khai cũ vẫn là dự kiến,
chưa có tệp UI. Cấu hình qua `viec.cau_hinh`, dữ liệu cần giữ qua
`viec.ngan`; snapshot/ảnh do kho Core giữ, không lưu bền trên engine.

DEMO `demo/DEMO-ban-chot.docx` có nhãn DEMO, bảng gộp/ô trống, 1.000.000 VND
và 2026-10-30; không chứa hồ sơ thật. Chạy bằng venv và
`PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1`:

```text
python -m kho_tri_thuc_sdk.thu e_doi_chieu/goi/e_doi_chieu
python -m pytest e_doi_chieu/tests -q
python e_doi_chieu/tests/kiem_doc_lap.py
```

Đã kiểm bằng Core giả (CoreGia), chưa kiểm Core thật/Linux. Kết quả thật
và các cửa Core còn thiếu tại `e_doi_chieu/docs/VIEC.md`; nguồn/băm tại
`NGUON.md`. DC-2 có DEMO sạch chạy trực tiếp bằng lệnh `thu`.

## Nhận cặp — DC-3

Đầu vào theo `docs/DC-1-KHAO-SAT.md` §2: một tệp JSON UTF-8, kèm
`tham_so.bam_yeu_cau` băm **nguyên bytes**, kiểm trước parse. JSON từ chối
khóa trùng, NaN/Infinity, surrogate lẻ, đuôi thừa và cây sâu hơn 64 mức.
Không nhận khóa quyền/pháp nhân/module tự khai, đường máy, URL hoặc base64.
Mọi tham chiếu đều mở bằng `viec.mo_tep`; kiểm kích thước/băm thật,
phiên bản nguồn, quan hệ `bam_dau_vao` của từng kết quả đọc, trang/hộp/ảnh.
Word được đọc lại bằng DC-2 và so nguyên kết quả đã ghim (trừ phiên bản
engine tạo kết quả); không lấy `word_da_chot=true` làm chứng nhận đã chốt.
OCR lỗi, thiếu trang hoặc nguyên văn rỗng đều từ chối, không ra `khop`.

Core phải cấp quyền tệp con và bảo đảm provenance/phiên bản gắn nguồn,
bao gồm kết quả OCR và ảnh đúng bản ký. Băm chỉ kiểm bytes. Khi thiếu
cửa tệp con sẽ trả `DC_THIEU_NGUON`; adapter DEMO chỉ ở tests,
không có nhánh giả lập/fallback trong runtime. PDF được kiểm dấu định dạng
vận chuyển, không tự đọc PDF hoặc gọi OCR để chứng thực lại nội dung.

Cấu hình đọc từ `viec.cau_hinh`, thiếu trả `CHUA_CAU_HINH`. Bộ JSON do Core cấp được
ghim nguyên bytes, SHA-256 phải khớp `cau_hinh.bam_bo_chuan_hoa` và mã bộ
khớp `ma_bo_chuan_hoa`. Quy ước nội bộ của bộ tại DC-3 (không đổi schema
loại chung): `phien_ban=1`, `phien_ban_bo` khớp tham chiếu, mã bộ và
`chuan_hoa` bắt buộc; các phần quy tắc khác giữ nguyên cho lát tiếp theo.
Ví dụ **DEMO**, không phải bộ nghiệp vụ đã cấp để chạy thật:

```json
{
  "phien_ban": 1,
  "phien_ban_bo": "DEMO-1",
  "ma_bo_chuan_hoa": "DEMO-NFC-1",
  "chuan_hoa": {
    "unicode": "NFC",
    "khoang_trang": "gop",
    "dau_nhay": "thang",
    "gach_noi": "thong_nhat",
    "ngat_dong": "noi_trong_doan",
    "ngat_tu_cuoi_dong": "chi_gach_noi_mem",
    "dau_chan_trang": [],
    "bo_so_trang": false
  }
}
```

Không có bộ nới lỏng mặc định. Ngoài `unicode`, các lựa chọn dạng chuỗi
còn nhận `giu_nguyen`; danh sách đầu/chân trang và cờ số trang luôn phải
khai rõ. NFC giữ dấu tiếng Việt, emoji và hỗ trợ cả Hangul Jamo. Nháy cong
đổi sang nháy thẳng; gạch U+2010…U+2014 đổi `-`, giữ dấu trừ U+2212.
Khoảng trắng được gộp; chỉ nối ngắt dòng bên trong đoạn, giữ biên cấu trúc
và `\f` giữa trang. Chỉ bỏ **soft hyphen + ngắt dòng giữa chữ** trong một
đoạn; không xóa gạch nối cứng hoặc nối số/mã hợp đồng. Không tự chuẩn kiểu
đánh số, từ vựng hay bỏ dấu trên bản so chính.
Khoảng trắng sau soft hyphen phải liền kề trong nguồn; không nối chữ hoặc
gộp ánh xạ qua một vùng đầu/chân trang đã bỏ.

Đầu/chân trang chỉ bỏ chuỗi đúng whitelist đã ghim và có story DOCX thật;
OCR còn cần vị trí lề và lặp ở ít nhất hai trang. Số trang chỉ bỏ nguyên
dòng `Trang n` hoặc `Trang n/tổng` ở lề, khớp số trang thật. Tiền, chữ số,
mã và nội dung thân giống header vẫn giữ. Mỗi vùng bỏ có offset/lý do;
không suy trang Word từ XML hoặc dựng hộp tọa độ mới.

Snapshot có hai nguyên phong bì văn bản, tham chiếu/băm nguồn, bộ/cấu hình,
ảnh/bằng chứng và bản chuẩn hóa. Mỗi bên `chuan_hoa` chứa `nguyen_van`,
`van_ban`, `anh_xa`, `vi_tri`, `da_bo`, `chua_neo_cau_truc`. Run ánh xạ là
`[đầu_chuẩn, cuối_chuẩn, đầu_gốc, cuối_gốc]`, Unicode nửa mở. Độ dài bằng
nhau là tịnh tiến; vùng co/giãn trỏ cả cụm gốc, ví dụ `Á` → `A\u0301`.
`vi_tri.ve_nguon(ban_chuan_hoa, a, b)` trả **các lát nguồn** và nút cấu trúc
giao nhau; lát có thể rời nhau khi bỏ soft hyphen/header. Đường dẫn nút
tính trong payload `van_ban_tai_lieu`, không phải đường tệp. Ô rỗng/gộp
vẫn có nút/offset; khối OCR lặp hoặc không neo được duy nhất chỉ có vị trí
trang và cảnh báo, không gán hộp đoán cho chữ. Giữ nguyên cây OCR gốc.

Snapshot đầy đủ tải bằng `tai_tep_ra`; phong bì schema đã duyệt chỉ giữ
tham chiếu/băm, trạng thái và số đếm. `da_nhan`: mới kiểm hai bản, các số
chưa đo là `null`, các bước sau `chua_kiem`, `ket_luan=null`,
`da_kiem_du=false`, `de_nghi_chan=true`. Không coi đây là kết luận máy.

Ngăn `luot_doi_chieu` dùng `lay_hoac_tao` theo pháp nhân, băm cặp, băm bộ
và phiên bản engine. Băm cặp gồm băm/phiên bản hai bản và băm các đầu ra
dẫn xuất/ảnh/bằng chứng, `ma_cap`, cảnh báo đầu vào và SHA-256 JSON cấu
hình đã điền mặc định (gồm các trần). Không phụ thuộc ID/tên tệp; đổi mã
cặp, cảnh báo hoặc cấu hình thì tạo lượt mới, không trả metadata cũ.

Chủ lượt có mã riêng mỗi lần thực thi, `luc_chiem`/`han_chiem` theo giây
Unix UTC. Cấu hình `thoi_han_chiem_luot_giay` là số nguyên dương,
không bắt buộc; khi bỏ trống, dùng `gioi_han.thoi_han_giay` của bước nhận
cặp cộng biên 60 giây (**180 giây** với manifest hiện tại). Lượt quá hạn
hoặc hàng cũ thiếu hạn được chiếm lại bằng CAS; chưa quá hạn đợi tối đa
khoảng một giây rồi trả `DC_DANG_XU_LY`, cho thử lại. Chủ cũ quay lại không
được chốt/cleanup đè chủ mới. Không dùng hạn này để xóa nhật ký hay ngăn.

CAS chốt thử lại tối đa ba lần, không tải lại tệp để thử CAS. Tái dùng
phải mở lại snapshot và **mọi tham chiếu cũ** bằng quyền việc hiện tại.
Nếu tệp cũ thiếu/hết hạn/không còn quyền, CAS chuyển `can_thu_lai`, rồi
chiếm lượt và dựng lại từ các nguồn **hiện tại đã kiểm quyền/băm/trần**.
Sai băm vẫn từ chối `DC_SAI_NGUON`, lỗi truyền vẫn giữ ngữ nghĩa SDK.
Hủy/lỗi nhường `can_thu_lai` bằng CAS, không xóa sổ hoặc đè chủ khác.
Ngăn Core chỉ giữ phong bì nhỏ, không toàn văn;
quyền/vòng đời snapshot, đồng hồ giữa worker, lease Core và CAS bền vẫn
cần Core xác nhận.

Các trần §2.3 được kiểm cả metadata và bytes thật: yêu cầu 1 MiB; từng tệp
gốc/ảnh/JSON nguồn ≤20 MiB, toàn việc ≤128 MiB bytes đọc (kể cả yêu cầu và
snapshot tái dùng); ≤60 trang, ≤20 triệu pixel/ảnh; ≤500.000 ký tự/bản và
tổng ≤1.000.000; snapshot ≤20 MiB, phong bì ≤64 KiB. Cấu hình chỉ được hạ
trần cứng, không cắt nội dung. ZIP vẫn chịu trần DC-2 và trần cấu hình.
Manifest khai trần đọc 20 MiB để SDK cho mở tệp con, engine tự giữ JSON
yêu cầu 1 MiB. SDK có thể từ chối đầu vào quá trần manifest trước handler.

PNG kiểm IHDR/pixel, CRC, EOF DEFLATE và đủ dòng/filter trong RAM; PNG
interlace chưa hỗ trợ sẽ từ chối. JPEG kiểm marker/khung/kích thước, **chưa
giải mã DCT** (`da_giai_ma=false`): DC-8 phải giải mã thực bằng thư viện đã
ghim trước quét. Không suy phép đổi `pt`↔`px`, DPI hoặc xoay từ metadata tự
khai; giữ tọa độ nguồn và kích thước ảnh riêng. DC-3 không đánh dấu đã quét.

`thu` tiếp tục kiểm DEMO Word 1/1; nhận cặp được kiểm end-to-end trong
pytest với CoreGia 2.5.0/adapter tệp con, không thêm DEMO thành công
giả vào runtime thiếu quyền/cấu hình. Lớp bọc handler đổi lỗi bất ngờ thành
câu cố định để không in nội dung ngoại lệ; không sửa SDK và chưa
khép nợ log lỗi ngoài handler của SDK.

## DC-4 — So văn bản hai bên

`doi_chieu.so_van_ban@1` nhận hồ sơ `da_nhan`, trả `da_so`. Hai tham số
`bo_quy_tac_json` và `bam_bo_quy_tac` phải khớp **nguyên bytes** bộ đã ghim
ở DC-3, không chỉ cùng nội dung JSON. Bước so đọc lại snapshot và mọi nguồn
qua SDK, kiểm băm/quyền/cấu hình/chuẩn hóa. Không sửa nguồn DC-3; snapshot
mới giữ `ho_so_truoc` (tham chiếu+băm), nguồn/bộ và nguyên văn bất biến.

Căn Điều → Khoản → câu, bảng → dòng → ô, kể cả bảng lồng, ô trống và ô gộp.
Nhãn NFC/NFD được nhận diện; không biến số tiền đầu dòng thành Khoản.
Neo theo từng lần xuất hiện và chuỗi có thứ tự (LIS); không bật autojunk,
không chạy phép so ký tự bậc hai trên cả tài liệu. Cụm lớn không có neo
được giữ như phép thay đầy đủ; không có neo để căn hai tài liệu hoặc bảng
không định vị được thì trả `DC_KHONG_CAN_DUOC`. Bảng OCR lặp cần offset
nguồn kiểm lại được; không có offset thì phải tìm được duy nhất trong trang.

Snapshot có `edit_script` (toàn văn) và `diem_lech` (ứng viên):

- Mỗi bước script có `phep`, `word`, `ban_ky`, `can_cu`, `ma_diem` hoặc null.
  Mỗi bên giữ `nguyen_van`, offset Unicode `[bat_dau,ket_thuc)`, lát
  `chuan_hoa` và `vi_tri` thật hoặc null. Script phủ liên tục từ 0 đến hết
  **cả nguyên văn và bản chuẩn hóa**; kiểm tái dựng trước khi tải lên Core.
  Không tách cụm Unicode co/giãn dùng chung nguồn; phần chuẩn hóa đã duyệt
  vẫn giữ nguyên văn bằng phép `tuong_duong_chuan_hoa`.
- Điểm chữ giữ phép `chen`/`xoa`/`thay`; điểm cấu trúc còn có `dao`, thiếu/
  thừa Điều/Khoản/bảng và đổi hình dạng bảng. Đảo Điều vẫn kiểm các Khoản
  bên trong. Script chữ giữ thứ tự hai nguồn bằng chèn/xóa; điểm cấu trúc
  ghi riêng căn cứ đảo, không làm mất văn bản để tạo một neo giao nhau.
- `ma_diem` băm nguồn/phiên bản/bộ/văn bản/offset/phép/căn cứ, không dùng UUID
  hoặc vị trí mảng. Lượt bỏ dấu chỉ thêm nhóm `chi_lech_dau`; thuê/thuế và
  mọi ứng viên vẫn còn. `cho_phan_loai=true`, `muc_san=null`, `muc=null`;
  `quy_tac_cung`, `lech_dau`, AI, OCR kém và sửa tay còn chưa kiểm.
- Điểm trang giữ ảnh/băm/số trang thực trong căn cứ; chưa có ánh xạ chữ
  Word của ảnh render thì hai lát chữ là null, không dựng offset giả.
  `tom_tat.so_diem` đã biết; số mức chưa phân loại vẫn null. Luôn giữ
  `da_kiem_du=false`, `ket_luan=null`, `de_nghi_chan=true` ở DC-4.

Kiểm trang bảo thủ: có PDF render và ảnh trong JSON chưa chứng minh render
thuộc Word này. Cửa **C-DC-05 chưa có thật**. Lớp bọc tạm chỉ nhận liên kết
do Core gắn trong `viec.ngu_canh.doi_chieu_phan_trang` (không lấy từ JSON
caller/snapshot). Quy ước đề nghị, chưa phải API Core đã nghiệm thu:

| Trường | Giá trị phải khớp nguồn ghim |
|---|---|
| `phien_ban` | Số nguyên 1 |
| `bam_word`, `phien_ban_word` | Bản DOCX gốc |
| `bam_pdf_chuan` | PDF render của đúng bản Word, Core kiểm nguồn tạo |
| `bam_ban_ky` | PDF bản ký |
| `anh_word`, `anh_ban_ky` | Danh sách băm ảnh từng bên theo thứ tự trang |

Core phải tự xác minh liên kết render/ảnh, không chép lại tuyên bố của
caller; metadata ≤16 KiB. Thiếu cửa → `trang=chua_kiem`. Liên kết sai băm
→ `DC_SAI_NGUON`. Khi đủ liên kết và toàn bộ ảnh ghép được bằng băm trùng
chính xác, kiểm được thứ tự trang; đảo trang tạo điểm `dao`. Ảnh scan khác
pixel, khác dàn trang, thiếu ánh xạ nội dung trang hoặc số trang khác →
vẫn `chua_kiem`, không tự suy thiếu/thừa trang. Không dùng số dòng DOCX.

Ngăn có lượt riêng cho bước so, khóa gồm băm snapshot nhận, bộ, phiên bản,
trần hiệu lực và bằng chứng phân trang Core. `lay_hoac_tao` + CAS/chủ lượt/
hạn chiếm chống chốt trùng; cạnh tranh đang chạy trả `DC_DANG_XU_LY`, cho
thử lại. Không đổi hàng `da_nhan` của DC-3. Tái dùng kiểm lại quyền, snapshot
tiền nhiệm và tái dựng; tệp cũ hết quyền được dựng lại, sai băm bị từ chối.
Lỗi/hủy nhường bằng CAS, không ghi đè chủ khác. RAM mất khi khởi động lại.

Trần §2.3 và trần cấu hình lấy mức thấp hơn; kiểm 10.000 điểm, ký tự cả
nguyên văn/bản chuẩn hóa, tệp/phong bì/bytes và hạn 300 giây. Vượt trả
`DC_QUA_GIOI_HAN`, không tải bản cắt. Gọi `kiem_huy` theo cụm; tiến độ chỉ
câu cố định, không nội dung. Toàn bộ runtime dùng RAM/Ngan/tệp Core.

**Đã kiểm bằng Core giả (CoreGia):** ba lệnh bắt buộc đạt, 407 tests
(110 ca DC-4), 0 skipped. DEMO Word của lệnh `thu`: 1/1; đường nhận cặp
và so nằm trong pytest vì cần cấu hình/quyền tệp con. Phân trang dùng
provider DEMO giả (PDF có trang/ảnh thực); chưa đo renderer/OCR/Core thật.
# Xuất kết quả DC-9

`doi_chieu.xuat_ket_qua@1` nhận hồ sơ `da_so`/`da_quet_anh`/`da_hau_kiem`
được engine ghim trong Ngăn. Trả đủ 11 trường tĩnh theo phiếu và hai tệp
JSON/PDF thực trong kho Core. JSON giữ toàn bộ snapshot, bằng chứng, nhiễu,
tham chiếu nguồn đầu vào và băm PDF; PDF có số đếm/phần chưa kiểm ở đầu,
nguyên văn/vị trí/lý do/sàn của từng điểm, ảnh cắt có căn cứ và phụ lục nhiễu.
Không lấy bộ lọc UI làm giới hạn nội dung báo cáo.

Chưa kiểm đủ trả báo cáo dở `chua_doi_chieu_duoc`, `da_kiem_du=false`,
`de_nghi_chan=true`; giữ mọi điểm Nghiêm trọng và vùng sửa tay đã biết.
Điểm còn chờ phân loại bị từ chối `DC_HO_SO_CHUA_DU`. Sai nguồn/schema/
băm/quyền trả `DC_SAI_NGUON`. Core cần cấp lại manifest `doi_chieu_ocr_vung`
khi bước xuất kiểm lại ngoại lệ DC-7 cần OCR vùng; không tin boolean tự khai.
Tệp/vùng thiếu hệ tọa độ tin cậy được ghi rõ, không suy trang/hộp Word.

Font Roboto Apache 2.0 đóng trong `tai_nguyen/font/`; thiếu hoặc sai băm
trả `DC_THIEU_TAI_NGUYEN`. PDF là ảnh raster 150 dpi xấp xỉ, không có lớp
text tìm kiếm; JSON là dữ liệu chuẩn. Mỗi tệp PDF tối đa trần `tep_mib`
(không quá 20 MiB), tối đa 2.000 trang theo ngân sách bảo vệ RAM/thời hạn;
vượt trần từ chối toàn lượt, không cắt nội dung. Tất cả dựng trong RAM,
không tệp tạm hoặc đệm bền trên engine. Tải tệp lỗi trả `DC_KHONG_XUAT_DUOC`.

Core/module giữ quyền, vòng đời tệp, xác nhận người dùng và hiệu lực thực
tế. Engine không phát sự kiện riêng hoặc chốt xác nhận. Các kiểm tra hiện
tại **đã kiểm bằng Core giả (CoreGia)**; không chứng nhận Core/Linux thật,
nguồn từ điển/ngưỡng OCR hoặc chất lượng detector DC-13.

## TS-DC — Trình soạn Cài đặt bước (21/11/2026)

Màn mới `ui/soan_quy_tac.js` dành riêng cho `doi_chieu.so_van_ban@1`.
Không dùng màn cấu hình engine để cất tham số bước. Cửa nạp **D2 chưa có
trong SDK 2.5.0**; bản khai dự kiến ở `KHAI-SDK-2.1.json`, không sửa
`engine.json`. Đã kiểm bằng Core giả (CoreGia), chưa kiểm Core thật.

**Giới hạn theo hợp đồng hiện có:** tám quy tắc cứng trong `quy_tac.py`
và sáu cặp đổi nghĩa trong `tu_dien.py` luôn được bảo vệ, chỉ đọc trên
màn. Lõi không nhận danh sách bật/tắt quy tắc hoặc danh sách cặp đổi nghĩa
trong `bo_quy_tac_json`. TS-DC không tạo trường JSON mà lõi bỏ qua. Phần
soạn được là danh sách vùng bảo vệ bổ sung và các giá trị định dạng
số/tiền/ngày có sẵn của bộ đã duyệt. Nếu yêu cầu thêm/xóa quy tắc hoặc
cặp đổi nghĩa tùy ý thì cần lead làm rõ một lát nghiệp vụ riêng.

### Hướng dẫn tham số bước

- Chọn **toàn bộ bộ đã duyệt** từ Core, gồm cả chuẩn hóa. Không nhập
  riêng `quy_tac_cung` thay cho bộ. Không có bộ nới lỏng mặc định.
- `bo_quy_tac_json`: chuỗi JSON bắt buộc, tối đa 65.536 ký tự **và**
  65.536 byte UTF-8; không khóa trùng, số vô hạn, surrogate lẻ, cây quá
  64 cấp. Trình soạn từ chối số nguyên vượt độ chính xác JavaScript để
  tránh làm tròn phần dữ liệu được giữ lại khi sửa.
- `bam_bo_quy_tac`: bắt buộc, `sha256:` + 64 ký tự hex; băm **nguyên
  bytes UTF-8** của chuỗi trên. Màn xuất đồng thời hai tham số; không
  sửa định dạng hoặc ngắt dòng sau khi băm. Không sửa gì thì giữ nguyên
  bytes bộ đọc vào.
- Sau sửa, Core/module phải duyệt và ghim **cùng bytes** bộ tại bước
  nhận cặp; băm mới không tự chứng minh đã được duyệt. Chỉ sửa Cài đặt
  bước so mà không đổi bộ ghim ở bước nhận cặp sẽ bị engine từ chối.
- Danh sách vùng rỗng không tắt quy tắc tự động. Bộ cũ chưa khai
  `quy_tac_cung` được giữ nguyên; màn không tự thêm phần này.

| Trường | Kiểu, bắt buộc | Ý nghĩa và giá trị cho phép |
|---|---|---|
| `phien_ban` | Số nguyên, có | `1` |
| `phien_ban_bo` | Chuỗi, có | Phiên bản bộ đã ghim, ví dụ `DEMO-1` |
| `ma_bo_chuan_hoa` | Chuỗi, có | Mã bộ khớp cấu hình, ví dụ `DEMO-NFC-1` |
| `chuan_hoa` | Đối tượng, có | Giữ nguyên phần bộ đã duyệt; cấu trúc bên dưới |
| `chuan_hoa.unicode` | Chuỗi, có | `NFC`, giữ dấu tiếng Việt |
| `chuan_hoa.khoang_trang` | Chuỗi, có | `gop` hoặc `giu_nguyen` |
| `chuan_hoa.dau_nhay` | Chuỗi, có | `thang` hoặc `giu_nguyen` |
| `chuan_hoa.gach_noi` | Chuỗi, có | `thong_nhat` hoặc `giu_nguyen` |
| `chuan_hoa.ngat_dong` | Chuỗi, có | `noi_trong_doan` hoặc `giu_nguyen` |
| `chuan_hoa.ngat_tu_cuoi_dong` | Chuỗi, có | `chi_gach_noi_mem` hoặc `giu_nguyen` |
| `chuan_hoa.dau_chan_trang` | Mảng chuỗi, có | Tối đa 100 chuỗi được duyệt, mỗi chuỗi 1–1.000 ký tự; ví dụ `[]` |
| `chuan_hoa.bo_so_trang` | Boolean, có | `true` chỉ bỏ số trang đã xác minh; ví dụ `false` |
| `quy_tac_cung` | Đối tượng, tùy chọn cho bộ cũ | Không tự thêm khi thiếu; có thì đủ năm trường dưới |
| `quy_tac_cung.phien_ban` | Số nguyên, có | `1` |
| `quy_tac_cung.dinh_dang_so` | Mảng đối tượng, có | Tối đa 10 mục `{nghin, thap_phan}`; ví dụ `[{"nghin":".","thap_phan":","}]` |
| `dinh_dang_so[].nghin` | Chuỗi hoặc null, có | `null`, dấu chấm, dấu phẩy, khoảng trắng |
| `dinh_dang_so[].thap_phan` | Chuỗi hoặc null, có | `null`, dấu chấm hoặc dấu phẩy; khác dấu hàng nghìn nếu có |
| `quy_tac_cung.don_vi_tien` | Đối tượng, có | Tối đa 100 tên → mã tiền tệ; tên không rỗng, ≤100 ký tự, không trùng sau chuẩn hóa; mã 3 chữ hoa. `đồng`/`vnđ` phải là `VND`, mã tiền tệ tường minh không đổi sang mã khác |
| `quy_tac_cung.dinh_dang_ngay` | Mảng chuỗi, có | 1–3 mục trong `YYYY-MM-DD`, `DD/MM/YYYY`, `MM/DD/YYYY`; đây là định dạng nguồn, màn hiển thị ngày/tháng/năm |
| `quy_tac_cung.vung_bao_ve` | Mảng đối tượng, có | 0–1.000 vùng bổ sung; `[]` vẫn giữ bảo vệ tự động |
| `vung_bao_ve[].ben` | Chuỗi, có | `word` hoặc `ban_ky` |
| `vung_bao_ve[].loai` | Chuỗi, có | `ben_ky`, `nguoi_dai_dien`, `chuc_vu`, `mst`, `stk`, `dia_chi`, `so_hop_dong` |
| `vung_bao_ve[].bat_dau` | Số nguyên, có | Vị trí Unicode code point 0-based, không phải UTF-16/byte |
| `vung_bao_ve[].ket_thuc` | Số nguyên, có | Cuối không tính; `0 ≤ bat_dau < ket_thuc ≤ 500000` |
| `vung_bao_ve[].nguyen_van` | Chuỗi, có | Không rỗng, phải khớp đúng lát nguồn; ví dụ `Công ty DEMO Ánh Dương` |
| `vung_bao_ve[].bam_van_ban` | Chuỗi, có | SHA-256 toàn văn nguồn với tiền tố `sha256:`, không dùng băm tệp |
| Các phần khác của bộ đã ghim | Giữ nguyên | Ví dụ `lech_dau` chứa tham chiếu từ điển/ngưỡng; TS-DC không soạn hay tự phê duyệt phần đó |

Mẫu **DEMO** đầy đủ để minh họa, không phải bộ đã được cấp cho vận hành:

```json
{
  "phien_ban": 1,
  "phien_ban_bo": "DEMO-1",
  "ma_bo_chuan_hoa": "DEMO-NFC-1",
  "chuan_hoa": {
    "unicode": "NFC", "khoang_trang": "gop", "dau_nhay": "thang",
    "gach_noi": "thong_nhat", "ngat_dong": "noi_trong_doan",
    "ngat_tu_cuoi_dong": "chi_gach_noi_mem",
    "dau_chan_trang": [], "bo_so_trang": false
  },
  "quy_tac_cung": {
    "phien_ban": 1,
    "dinh_dang_so": [{"nghin": ".", "thap_phan": ","}],
    "don_vi_tien": {"VND": "VND", "đồng": "VND"},
    "dinh_dang_ngay": ["YYYY-MM-DD"],
    "vung_bao_ve": []
  }
}
```

### Cửa nhúng D2 đề nghị — chưa phải API SDK

Core nạp `default(goc, KttCore, {cua})`; màn chỉ chọn engine qua
`KttCore.engine("e_doi_chieu")`, không gọi mạng/ngăn/cấu hình/bí mật.
`cua` là adapter host Cài đặt bước đang thiếu, tương tự cửa host của
màn kết quả; không thêm phương thức giả vào `KttCore`:

- `cua.doc()` → `{tham_so: {bo_quy_tac_json, bam_bo_quy_tac}, phien_ban}`.
- `cua.luu({tham_so: {bo_quy_tac_json, bam_bo_quy_tac}, phien_ban})`
  → `{da_luu: true, phien_ban}` mới. Core xác thực admin, CAS và gộp
  nguyên tử hai tham số vào đúng bước, giữ mọi tham số khác.
- Kết quả mount có `doc_gia_tri()` trả đúng chuỗi giá trị tham số.
  Thiếu cửa, lỗi đọc, sai băm, thiếu phiên bản thì khóa xuất/áp dụng.
  Xung đột hoặc chưa xác nhận lưu thì khóa tới khi tải lại; không tự
  thử lại ghi. Màn kiểm cấu trúc; engine vẫn kiểm nguồn/băm/duyệt thật.

Không có máy/dịch vụ ngoài hay bí mật trong TS-DC: nút kiểm chỉ kiểm bộ
cục bộ, không có nút kết nối/API key và không thêm thao tác Python.
Schema cấu hình và ba màn cũ thuộc lát UI-DC song song, không sửa ở đây.
Ảnh DEMO, cách dựng và phần cần Core: `../../docs/anh-ts-dc/` và mục
TS-DC trong `../../docs/VIEC.md`.

```powershell
node --test e_doi_chieu/tests/ui/ts_dc.test.mjs
node e_doi_chieu/tests/ui/dung_anh_ts_dc.mjs
```

## Màn quản trị trên Core — MAN

Bản 0.10.0 khai một `giao_dien_quan_tri` quyền `admin`, điểm vào
`ui/index.js`, hai thẻ **Cấu hình** và **Lỗi OCR thường gặp**. Core nạp
`hienThi(root, {sdk, engine, signal, goc_tai_nguyen})`; dọn màn hủy các
lượt đọc/lưu qua signal, không vẽ phản hồi cũ. CSS là tài nguyên riêng
`ui/quan_tri.css`; chỉ bốn tệp quản trị khai trong danh sách tài nguyên.
Cấu hình đọc/lưu CAS qua SDK, giữ hành vi/trần của UI-DC.

Danh mục OCR chỉ đọc: nhập mã UUID pháp nhân do quản trị Core cấp rồi
bấm **Xem danh mục**. Màn gọi `KttCore.engine` với `phap_nhan_id` rõ ràng,
Core kiểm quyền; đổi mã lập tức hủy lượt cũ và xóa danh mục. Phân trang
qua `ngan.tim(ngan, loc, trang)` đúng SDK 2.7. Không suy quyền từ UUID.
SDK màn quản trị chưa có cửa liệt kê/chọn pháp nhân theo tên; cần Core
bổ sung bộ chọn chung để thay thao tác nhập mã này.

`thao_tac_quan_tri` rỗng: không có hàm kiểm dịch vụ/quản trị độc lập.
`loi_ocr.de_xuat/duyet` và `xac_nhan.py` cần cổng tin cậy C-DC-03/Q14
(danh tính, quyền hồ sơ, thời điểm, nguồn đã duyệt), chưa thể đăng ký
bằng `tac.dau_vao/ngan/cau_hinh`. Không tạo thao tác giả hoặc nhận quyền
người dùng tự khai; ca thành công/lỗi/quá hạn dịch vụ quản trị không áp dụng.

Giữ nguyên `ui/ket_qua.js` cho hồ sơ/module và `ui/soan_quy_tac.js` cho
Cài đặt bước TS-DC. SDK 2.7/2.8 chưa có cửa nạp hai thành phần này:
không khai chúng làm màn quản trị. Bản khai cũ được chuyển nguyên bytes
vào `../../LUU-TRU/MAN/`, không xóa. Chi tiết cần Core tại
`../../docs/VIEC.md`, mục MAN.

Đã kiểm bằng Core giả (CoreGia), DOM/KttCore giả; ảnh DEMO màn rộng/hẹp
ở `../../docs/anh-man/`. Chưa kiểm trong trình duyệt Core thật.
