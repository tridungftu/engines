# Hướng dẫn viết module cho Core

SDK 2.8.0 dùng chung cho module và engine (**nháp — chờ Anh duyệt phát hành**). Bắt đầu từ `module-demo/demo_ho_so/` trong bộ phát hành: `module.json` là phiếu khai báo; `backend/` xử lý; `frontend/` hiển thị; `schema/` và `contract/` mô tả dữ liệu. Xem `API-CORE-v1.md` để tra API chung.

## Khai báo gói

Trong `module.json`, đặt `phien_ban_manifest: 2`, `loai: "module"`, `ma`, `ten`, `phien_ban`, `nha_phat_trien`, `tuong_thich`, `goi`, `backend`, `tien_trinh`, `giao_dien`, `quyen`, `hanh_dong`, `ma_loi`, `du_lieu`, `contract`, `nut`. Mã module gồm 3–31 ký tự, bắt đầu bằng chữ thường; các ký tự sau là chữ thường, số hoặc dấu gạch dưới. `goi` khai `tep_kiem_ke`, thuật toán băm và `phu_thuoc_module` (có thể rỗng). `backend.diem_vao` trỏ tới điểm vào Python; `tien_trinh` khai cả `nhan_listener` và `che_do_mac_dinh`. `giao_dien.tai_nguyen` phải chứa `diem_vao`.

Mỗi quyền có mã `<tai_nguyen>.<dong_tu>` và tên hiển thị. Động từ chỉ được là `xem`, `xem_du`, `lap`, `sua`, `kiem`, `duyet`, `huy`; nút tạo bản ghi dùng `lap`, sửa bản ghi dùng `sua`. Core gắn mã module vào quyền khi cài. Xem các quyền `ho_so.xem`, `ho_so.lap` trong mẫu.

Mỗi phần tử `hanh_dong` khai `ma`, `ten`, `phuong_thuc`, `duong_dan`, `quyen`, schema `dau_vao`/`dau_ra` khi cần, `kieu` (`dong_bo` hoặc `nen`) và `chong_trung`. Bộ chạy SDK hiện chưa hỗ trợ hành động `nen`; mẫu dùng `dong_bo`. Core tạo route `/api/v1/module/{ma}{duong_dan}`, kiểm phiên, thành viên module và schema trước khi chuyển yêu cầu cho module theo hợp đồng `cd44`; module tự kiểm quyền hành động/pháp nhân. Đường dẫn có thể chứa biến như `{id}`. Với `chong_trung: true`, bên gọi gửi `Idempotency-Key`. Xem hai hành động đọc trong mẫu.

Khai `ma_loi` gồm `ma`, mã `http`, `thong_diep` tiếng Việt dễ hiểu; backend trả mã lỗi nghiệp vụ đã khai. Phong bì API dạng phẳng gồm `ma`, `thong_diep`, `request_id`, `thu_lai_duoc`, và có thể có `chi_tiet`. Màn hiển thị `thong_diep`; mã và `request_id` đặt trong “Chi tiết hỗ trợ” thu gọn. Không đưa dữ liệu nghiệp vụ hoặc bí mật vào câu lỗi.

`du_lieu.ngan` khai từng ngăn và các cột `ma`, `ten`, `kieu`; Core tạo khối và cột chuẩn, phân tách dữ liệu theo pháp nhân. Các kiểu gồm `van_ban`, `so`, `so_tien`, `ngay`, `co_khong`, `tep`, `khoa_noi` (khai thêm `ngan_dich`), `jsonb` (bắt buộc khai `cau_truc`). Mẫu khai ngăn `ho_so`, trong đó `tep_goc` tham chiếu tệp. `contract.cong_bo` khai dữ liệu công bố: mã, phiên bản, module sở hữu, tệp mô tả, schema, ví dụ, quyền đọc và ngăn nguồn; xem các tệp tương ứng trong `contract/` của mẫu.

**Cột JSONB chứa danh sách hoặc cấu trúc trong một ô** (CĐ-48, dự thảo SDK 2.6.0; Core có migration tới 215). Khai tại `du_lieu.ngan[].cot[]`, ví dụ phần `du_lieu` trong manifest:

```json
{
  "du_lieu": {
    "ngan": [{
      "ma": "phieu_demo",
      "ten": "Phiếu DEMO",
      "cot": [{
        "ma": "chi_tiet",
        "ten": "Chi tiết dòng",
        "kieu": "jsonb",
        "bat_buoc": false,
        "cau_truc": {
          "loai": "danh_sach",
          "toi_da": 200,
          "truong": {
            "ma_hang": {"kieu": "van_ban", "bat_buoc": true, "dai_toi_da": 50},
            "so_luong": {"kieu": "so", "bat_buoc": true},
            "don_gia": {"kieu": "so_tien", "bat_buoc": false}
          }
        }
      }]
    }]
  }
}
```

Gốc khuôn là `danh_sach` hoặc `doi_tuong`; mỗi trường khai `kieu`, `bat_buoc`. Các kiểu và giới hạn xem [ghi chú 2.6.0](../THAY-DOI-2.6.0.md). Giá trị `don_gia` có dạng `{"so": "12500.00", "ma_tien_te": "VND"}`; không mặc định mã tiền tệ. Core tự tạo CHECK kiểm khuôn và trigger lịch sử cũ → mới; không nhận trường lạ. JSONB không dùng làm khóa, duy nhất, khóa nối (`ngan_dich`), hoặc cột lọc/sắp xếp; các cột phục vụ tra cứu vẫn là cột thường. Với ngăn module mới, cột `so_tien` thường cũng phải gửi `<ma>_tien_te` khi có tiền; ngăn đã cài giữ nguyên.

`nut` khai mã (tối đa 32 ký tự, khớp `^[a-z][a-z0-9_]{0,31}$`), tên, phần hiển thị, thao tác đầu, loại và giới hạn tệp nhận, ngăn kết quả, quyền và `sdk_dung`. Khai đúng các thao tác SDK cần dùng trong `hanh_dong[].sdk_dung` hoặc `nut[].sdk_dung`, chẳng hạn `quy_trinh.ket_qua`, `ngan.doc`, `ngan.them`, `ngan.sua`. Admin gắn quy trình và ghép trường kết quả với cột ngăn trên Core; gói không ấn định quy trình.

## Viết backend và giao diện

Trong `backend/xu_ly.py`, viết hàm `(sdk, yeu_cau)` và bảng `XU_LY` theo `hanh_dong.ma`. `yeu_cau` gồm `duong_dan`, `truy_van`, `than`, `ngu_canh`; kết quả phải khớp schema đầu ra. `backend/chay.py` chuyển bảng xử lý, bảng sự kiện và lớp lỗi cho `module_runtime.chay_theo_khai_bao`. SDK nhận ngữ cảnh do Core cấp và kiểm quyền; không tự chọn pháp nhân hay kết nối riêng từ yêu cầu.

`sdk.ngan(ma).doc(loc, gioi_han, con_tro)` trả `danh_sach` và `con_tro_tiep`; `loc` lọc bằng theo cột. Dùng `sdk.ngan(ma).them(dong)` hoặc `sdk.ngan(ma).sua(id, dong)` để ghi ngăn thuộc module, với thao tác được khai tương ứng. Mẫu đọc ngăn trong `danh_sach_ho_so` và `xem_ho_so`.

Khi quy trình gắn với nút hoàn tất, Core gửi `quy_trinh.xong` qua route nội bộ của nút; module không phải khai sự kiện nhận trong phiếu. SDK đọc tham chiếu kết quả rồi gọi hàm nhận với `tep_nut` và `ghep`. Xem `SU_KIEN` và `nhan_quy_trinh_xong` trong mẫu: hàm tự chọn cột tệp và ghi các giá trị được ghép vào ngăn bằng `ngan.them`. Không coi tham chiếu trên bus là toàn bộ nội dung kết quả.

### Nhận việc lỗi của nút (SDK 2.5.0)

Đăng ký thêm `quy_trinh.loi` trong cùng bảng `SU_KIEN` chuyển cho
`module_runtime.chay_theo_khai_bao`. Core gửi qua cùng kênh nội bộ có ký,
ủy nhiệm theo người bấm nút và pháp nhân của việc:

```python
def nhan_quy_trinh_loi(sdk, su_kien):
    ngan = sdk.ngan('ket_qua')
    dong = ngan.doc({'viec_id': su_kien['viec_id'], 'da_luu_tru': False},
                    gioi_han=2, con_tro=None)['danh_sach']
    if len(dong) != 1:
        raise LoiNghiepVu('VIEC_CHUA_GAN')  # Khai lớp lỗi và mã trong gói.
    return ngan.sua(str(dong[0]['id']), {
        'trang_thai': 'LOI', 'ma_loi': su_kien['ma_loi'],
        'thong_diep': su_kien['thong_diep']})

SU_KIEN = {'quy_trinh.xong': nhan_quy_trinh_xong,
           'quy_trinh.loi': nhan_quy_trinh_loi}
```

Payload tối thiểu gồm `su_kien`, `viec_id`, `ma_loi`, `thong_diep`.
`thong_diep` là câu tiếng Việt an toàn do Core cấp, không phải log engine.
SDK gọi hàm nhận lỗi trực tiếp, không đọc `quy_trinh.ket_qua` hay tệp kết quả.
SDK cũng cung cấp `loi = {ma, thong_diep, thu_lai_duoc: False}` cho hàm nhận.
Khai `ngan.doc`, `ngan.sua` trong `nut[].sdk_dung` nếu dùng như ví dụ;
không cần sửa ngăn nếu các cột đã có. Module dùng hàm mới khai SDK `>=2.5.0 <3.0.0`.

Dùng `viec_id` để tra đúng dòng, ghi trạng thái Lỗi và dừng polling dòng đó;
chỉ hiện thông điệp, mã lỗi nằm trong “Chi tiết hỗ trợ” thu gọn.
Module cũ không đăng ký hàm nhận lỗi vẫn được SDK trả nhận no-op.
Core giao lại **thông báo** nếu hàm nhận chưa thành công, tối đa 5 lần với giãn cách tăng dần;
không tự chạy lại việc. Biên nhận module ngăn ghi trùng khi giao lại.
Nếu sự kiện về trước lúc lưu liên kết, hãy báo chưa nhận để lần giao sau tra lại.

Để thử bằng CoreGia sau `chay_thu`/`chay_thu_demo`, gọi:
`core.phat_su_kien_quy_trinh(kq['id'], SU_KIEN, sdk_gia, viec_quy_trinh_id=viec_id)`.
`viec_id` là UUID đã lưu trong ngăn giả; bỏ tham số này thì dùng UUID ổn định từ mã việc giả.
CoreGia phát theo trạng thái XONG/LOI, dùng cùng hàm xử lý SDK, không phát lại khi đã nhận,
cho thử tối đa 5 lần khi hàm nhận ném lỗi, không chạy lại engine. Mỗi lời gọi thử giao một lần,
không chờ giãn cách thời gian thật. Với XONG có thể truyền thêm `tep_nut`, `ghep`.
Ca lỗi mẫu: gửi tệp `.txt` có byte sai UTF-8 qua quy trình dùng engine xuất thống kê DEMO;
`demo_ket_qua_nut` 1.0.2 nhận lỗi và ngừng chờ kết quả.

Trong `frontend/chinh.js`, đánh dấu phần tử bằng `data-ktt-nut="doc_tep"` và gọi `sdk.nut.dat('doc_tep', phan_tu)` như mẫu. Core chỉ vẽ nút khi quy trình đã áp dụng và người dùng có quyền; nếu không đánh dấu vị trí, Core đặt nút ở thanh thao tác của phần.

Trên Core cũ, `hienThi(phan_tu, tuy_chon)` nhận hàm `tuy_chon.quyen(op, {phap_nhan_id})` để màn tự ẩn chức năng. `op` là **mã hành động** trong `hanh_dong[].ma` (hoặc `xem_<phần>` / `danh_sach_<phần>` cho thao tác đọc của phần), **không** phải mã quyền như `dot_demo.lap`. Truyền mã quyền thì hàm luôn trả `false` và màn có thể trống. Với `hop_dong_quyen="cd44"`, dùng vai và ma trận riêng của module để tự kiểm; backend module phải kiểm quyền thật ở từng hành động.

Khi gắn quy trình vào nút, Admin phải ghép **ít nhất một** trường kết quả vào một cột ngăn của module, và kiểu phải khớp. Quy trình trả tệp thì ngăn cần một cột kiểu `tep` (ví dụ cột "Tệp kết quả" của `demo_ket_qua_nut`), kể cả khi module tự đọc tệp bằng `sdk.ket_qua.doc_tep`. Hãy khai cột này ngay từ bản đầu: Core chưa hỗ trợ nâng module khi ngăn thêm cột.

### Gửi tệp qua nút (C-RV-02)

SDK trình duyệt có `sdk.nut.chay(ma_nut, tep, {idempotency_key?})` trả Promise `{viec_id, vi_tri_cho}` (`vi_tri_cho` là số nguyên không âm hoặc `null`). Module và pháp nhân lấy từ ngữ cảnh hiện tại, không nhận từ tham số. SDK dùng route chạy nút hiện có, multipart một tệp, CSRF và khóa chống trùng tự sinh; máy chủ vẫn kiểm phiên, quyền nút, loại/dung lượng tệp, pháp nhân và chống trùng. Nếu gửi lại cùng ý định, giữ cùng khóa và cùng tệp.

Ví dụ trong hàm xử lý lựa chọn tệp của màn module; `tep` là File người dùng vừa chọn:

```javascript
const { viec_id, vi_tri_cho } = await sdk.nut.chay('doc_tep', tep);
// Lưu viec_id vào bản ghi module qua hành động đã khai của module.
// Khi hàm nhận quy trình về, dùng viec_id để tra đúng bản ghi.
```

Với nút tệp mặc định do Core vẽ, cũng nhận được mã việc:

```javascript
const huyNhan = sdk.nut.khi_gui('doc_tep', ({ viec_id, vi_tri_cho }) => {
  // Lưu liên kết bản ghi ↔ viec_id như khi tự gửi ở trên.
});
// Khi rời màn: huyNhan();
```

Muốn tự vẽ nút, dùng `sdk.nut.dat('doc_tep', phan_tu, {tu_ve:true})`, rồi gắn xử lý gửi ở trên. **Module phải tự ẩn nút khi người dùng không có quyền** hoặc chưa có quy trình áp dụng; lấy danh sách nút được phép qua `GET /api/v1/module/{ma}/nut` với pháp nhân hiện tại, cập nhật khi đổi ngữ cảnh. Core không tự ẩn phần tử module tự vẽ; máy chủ vẫn kiểm quyền và chặn 403. Dùng giao diện mặc định thì Core tự lọc quyền trước khi vẽ.

### Đọc tệp trong hàm nhận quy trình (C-RV-01)

SDK Python thêm `sdk.ket_qua.ds_tep(viec_id)` trả danh sách `{tep_id, ten, mime, kich_thuoc, sha256}` và `sdk.ket_qua.doc_tep(viec_id, tep_id)` trả **bytes**. Hai thao tác kênh tương ứng là `quy_trinh.ds_tep_ket_qua`, `quy_trinh.doc_tep_ket_qua`, đều là **đọc** và **không thuộc bộ mặc định**. Phải tự khai trong `nut[].sdk_dung` của nút có hàm nhận `quy_trinh.xong`; nếu đọc trong hành động thì khai ở `hanh_dong[].sdk_dung`. Ví dụ phần khai báo của nút (giữ các thao tác đang dùng):

```json
{"sdk_dung":["ngan.them","quy_trinh.ket_qua","quy_trinh.ds_tep_ket_qua","quy_trinh.doc_tep_ket_qua"]}
```

Module đã cài phải **phát hành lại gói** với khai báo mới; nâng wheel không tự bổ sung quyền. Ví dụ đọc một tệp JSON engine nộp trong hàm nhận:

```python
import json


def nhan_quy_trinh_xong(sdk, su_kien):
    viec_id = su_kien['viec_id']
    for tep in sdk.ket_qua.ds_tep(viec_id):
        if tep['mime'] == 'application/json':
            noi_dung = sdk.ket_qua.doc_tep(viec_id, tep['tep_id'])
            ket_qua = json.loads(noi_dung.decode('utf-8'))
            # Tự kiểm schema nghiệp vụ, tra bản ghi theo viec_id rồi lưu qua ngăn.
            return ket_qua


SU_KIEN = {'quy_trinh.xong': nhan_quy_trinh_xong}
```

Chỉ đọc việc thuộc nút của **chính module, cùng pháp nhân, đã XONG**, chỉ tệp engine nộp trong kết quả lượt XONG; không đọc tệp đầu vào. Core kiểm SHA-256/kích thước, trần cấu hình và `GIOI_HAN_TEP = 20_971_520` byte (20 MiB); SDK kiểm lại kích thước/SHA-256 trước khi trả bytes. Ngoài phạm vi, chưa xong, không có tệp (kể cả danh sách rỗng) hoặc tệp trong kho thiếu/sai băm/kích thước đều trả `KHONG_TIM_THAY`; vượt trần đọc Core trả `VUOT_GIOI_HAN_KICH_THUOC`; thiếu kho/kênh trả `CHUA_SAN_SANG`; phản hồi sai dạng, quá trần SDK hoặc sai kích thước/băm trả `PHAN_HOI_SAI_CONTRACT`. Hiện câu lỗi dễ hiểu; mã để trong “Chi tiết hỗ trợ” thu gọn. SDK 2.3.0 chỉ bổ sung, tương thích ngược với 2.2.0.

### Cửa module SDK 2.8.0 (nháp)

Core cần mã K236 + K240, K240b, K261, K262 và các migration **240, 242, 243 trở lên** (241 bỏ qua; có các migration nền 234, 237). Module dùng cửa mới khai `tuong_thich.sdk: ">=2.8.0 <3.0.0"`. Module cũ không khai khóa mới vẫn chạy; runtime module luôn dùng `sdk_core` do Core cấp, không dùng SDK đóng kèm module.

**Ngữ cảnh quyền:** `yeu_cau['ngu_canh']` trong hàm HTTP và `su_kien['ngu_canh']` của callback `quy_trinh.xong` / `quy_trinh.loi` có thêm `vai_module` (`ADMIN_MODULE`, `NGUOI_DUNG`, hoặc `None`) và `hop_dong_quyen="cd44"`. Phản hồi thao tác kênh `danh_tinh.hien_tai` cũng có hai khóa mới. Chỉ dùng ngữ cảnh Core đã kiểm; không tin vai từ thân yêu cầu. Khi hợp đồng là `cd44`, module tự kiểm quyền từng hành động và pháp nhân trước mọi thao tác. Core kiểm thành viên module. Ví dụ với hàm kiểm riêng do module định nghĩa:

```python
def danh_sach(sdk, yeu_cau):
    ngu_canh = yeu_cau['ngu_canh']
    if ngu_canh.get('hop_dong_quyen') == 'cd44':
        tu_kiem_quyen(ngu_canh, 'ho_so.xem')
    return sdk.ngan('ho_so').doc()
```

**Ngăn chung:** `sdk.ngan_chung.doc(ma_bang, loc=None, sau=None, gioi_han=50)` trả `{'dong': [...], 'tiep': UUID_hoac_None}`. Khai khóa gốc manifest v2 `"ngan_chung_doc": ["demo_danh_muc"]`; khai `"ngan_chung.doc"` trong `hanh_dong[].sdk_dung` hoặc `nut[].sdk_dung` của hàm sử dụng. Admin Core duyệt danh sách khi cài. Mã bảng không kèm `chung.`; `loc` lọc bằng theo cột thường; `gioi_han` từ 1–100; trang sau truyền lại `tiep` vào `sau`. Ngăn chung toàn tập đoàn, không có chiều pháp nhân; Core ghi kiểm toán lượt đọc.

```python
trang = sdk.ngan_chung.doc('demo_danh_muc', loc={'ma': 'DEMO'}, gioi_han=50)
# Nếu trang['tiep'] khác None: đọc tiếp với sau=trang['tiep'].
```

**Tệp backend:** dùng lại khóa gốc `"tep": true`, khai `"tep.doc"`, `"tep.ghi"` trong `sdk_dung` của hành động hoặc nút cần dùng:

- `sdk.tep.doc(tep_id)` trả `{tep_id, ten, mime, kich_thuoc, du_lieu: bytes}`, chỉ tệp thuộc chính module; SDK kiểm kích thước và SHA-256.
- `sdk.tep.ghi(ten, mime, du_lieu)` trả `{tep_id, ten, mime}`; dữ liệu phải là bytes; đọc/ghi tối đa **20 MiB**. Tên chuẩn hóa NFC, không rỗng, tối đa **240 ký tự**, không chứa `/`, `\`, `:`, ký tự điều khiển hoặc là `.` / `..`. MIME dạng `type/subtype`; Core nhận dạng lại từ nội dung và trả MIME thực tế.
- Core kiểm thành viên, ghi kiểm toán, tự tạo tài liệu `tep_module` cùng giao dịch ghi tệp; tải trên màn bằng `sdk.tep.tai_tep(tep_id)`.

```python
tep = sdk.tep.doc(yeu_cau['than']['tep_id'])
ban_sao = sdk.tep.ghi('ban-sao-demo.txt', tep['mime'], tep['du_lieu'])
```

**Ghi vào Core và ghi ngăn module trong cùng một việc — `HaiBuoc`:** hành động hoặc nút khai **ghi vào Core** trong `sdk_dung` (`tep.ghi`, `ngan_core.them`, `ngan_core.sua`, `ngan_core.ghi_lo`) thì phần ghi Core chạy **trước** giao dịch module (không được ghi Core khi giao dịch module đang mở). Hàm một bước khi đó **không có `sdk.ngan`**: gọi `sdk.ngan(...)` sẽ lỗi `SDK_NGU_CANH` (Core thấy `KENH_XAC_THUC_KHONG_HOP_LE`), nhật ký tiến trình module ghi `SDK_NGAN_TRUOC_GIAO_DICH`. Việc nào cần cả hai thì tách bằng `HaiBuoc(truoc, trong, kiem=None)`:

- `kiem(sdk, du_lieu)`: tùy chọn, chạy trước `truoc`, có `sdk.ngan` để đọc ma trận quyền của module. Với hành động/nút khai ghi Core, SDK mở giao dịch module **READ ONLY** riêng rồi đóng hoàn toàn trước `truoc`; ghi ngăn bị CSDL từ chối, ghi Core báo `XUNG_DOT`. Giá trị trả về bỏ qua.
- `truoc(sdk, du_lieu)`: chạy trước giao dịch module; dùng `sdk.ket_qua`, `sdk.tep` (kể cả `tep.ghi`), `sdk.ngan_core`…; **không** có `sdk.ngan`. Có thể để `None`.
- `trong(sdk, du_lieu, ket_qua_truoc)`: chạy trong giao dịch module; có `sdk.ngan`, đọc Core được, **không** ghi Core. `ket_qua_truoc` là đúng giá trị `truoc` trả (giữ trong bộ nhớ của lượt, không giới hạn kiểu, nên trả gọn).
- `du_lieu` là `yeu_cau` (hành động) hoặc sự kiện quy trình (nút). Hành động/nút không khai ghi Core thì `kiem`, `truoc`, `trong` chạy liền nhau trong cùng giao dịch module thường (không mở giao dịch chỉ đọc riêng).
- Lỗi nghiệp vụ ở `kiem` (đăng ký bằng `loi_nghiep_vu`, mã có trong `ma_loi`) trả phong bì lỗi đã khai, không chạy `truoc`/`trong`; lỗi khác tiếp tục nổi lên. Nên kiểm lại quyền ở đầu `trong`, vì quyền có thể đổi sau giao dịch kiểm tra. Bỏ `kiem` hoặc để `None` giữ hành vi hai bước cũ.
- Lỗi ở `truoc` thì không mở giao dịch module; nút được Core giao lại theo lịch thử lại như cũ. `truoc` chạy lại khi giao lại nên phải tất định (cùng đầu vào cho cùng tệp/khóa).
- Import: `from kho_tri_thuc_sdk.module_runtime import HaiBuoc` (SDK 2.8.0). Dùng cho giá trị của bảng xử lý hành động và bảng sự kiện nút (`quy_trinh.xong`, `quy_trinh.loi`).

```python
from kho_tri_thuc_sdk.module_runtime import HaiBuoc

# LoiNghiepVu được module định nghĩa và truyền vào chay_theo_khai_bao;
# KHONG_DU_QUYEN phải được khai trong ma_loi của module.json.
def kiem_quyen(sdk, du_lieu):
    quyen = sdk.ngan('ma_tran_quyen').doc(loc={
        'nguoi_dung_id': du_lieu['ngu_canh']['nguoi_dung_id'],
        'hanh_dong': 'nhan_ket_qua'}, gioi_han=1)['danh_sach']
    if not quyen or not quyen[0]['duoc_phep']:
        raise LoiNghiepVu('KHONG_DU_QUYEN')

def chep_tep(sdk, su_kien):            # trước giao dịch: đọc kết quả, ghi tệp vào Core
    tep = sdk.ket_qua.ds_tep(su_kien['viec_id'])[0]
    du_lieu = sdk.ket_qua.doc_tep(su_kien['viec_id'], tep['tep_id'])
    return sdk.tep.ghi(tep['ten'], tep['mime'], du_lieu)

def ghi_lan_chay(sdk, su_kien, tep):    # trong giao dịch: ghi ngăn module
    kiem_quyen(sdk, su_kien)           # kiểm lại trước khi ghi ngăn
    ngan = sdk.ngan('lan_chay')
    dong = ngan.doc(loc={'viec_id': su_kien['viec_id']}, gioi_han=1)['danh_sach'][0]
    return ngan.sua(str(dong['id']), {'trang_thai': 'XONG', 'tep_id': tep['tep_id']})

SU_KIEN = {'quy_trinh.xong': HaiBuoc(chep_tep, ghi_lan_chay, kiem=kiem_quyen),
           'quy_trinh.loi': HaiBuoc(None, lambda sdk, su_kien, _: ...)}
```

**Màn module:** `hienThi(phan_tu, tuy_chon)` nhận `tuy_chon.vai_module`, `tuy_chon.hop_dong_quyen` từ máy chủ. `tuy_chon.quyen` giữ tương thích; với `cd44`, module tự ẩn chức năng bằng ma trận của mình và vẫn kiểm ở backend.

`sdk.phap_nhan.danh_sach({ con_tro, signal } = {})` trả Promise `{ danh_sach: [{ id, ten, la_demo }], con_tiep, con_tro_tiep }` của phiên đăng nhập, tối đa 100 dòng/trang. Bỏ `con_tro` ở trang đầu; khi `con_tiep` là `true`, truyền `con_tro_tiep` vào `con_tro` để đọc trang sau. `signal` tùy chọn để hủy yêu cầu.

`await sdk.phap_nhan.chon(id)` tự lật trang kiểm pháp nhân được phép rồi đổi ngữ cảnh và dựng lại màn. Lỗi có thể gặp: `NGU_CANH_DA_DOI` (ngữ cảnh đã đổi), `NGU_CANH_KHONG_HOP_LE` (không thể chọn trong màn này), `PHAP_NHAN_KHONG_HOP_LE` (id không hợp lệ hoặc không thuộc danh sách). Không dùng tiếp SDK/ngữ cảnh cũ sau khi đổi. Khung Core vẫn giữ ô chọn pháp nhân.

```javascript
const trang = await sdk.phap_nhan.danh_sach();
// Khi con_tiep là true, đọc thêm với { con_tro: trang.con_tro_tiep }.
// Trong sự kiện người dùng chọn một pháp nhân từ danh sách:
// await sdk.phap_nhan.chon(trang.danh_sach[0].id);
```

**Lỗi backend:** bắt `kho_tri_thuc_sdk.kenh_khung.LoiKenh`, đọc thuộc tính `ma`. Các mã: `KENH_KHONG_DU_QUYEN` (403), `CHUNG_KHONG_QUYEN` (403), `CHUNG_KHONG_THAY` (404), `CHUNG_DAU_VAO` (400), `TEP_KHONG_THAY` (404), `TEP_QUA_LON` (413), `TEP_DAU_VAO` (400), `LOI_NOI_BO` (500). HTTP là mã tương ứng theo hợp đồng. Module chuyển sang mã nghiệp vụ đã khai và câu tiếng Việt; mã kỹ thuật để trong “Chi tiết hỗ trợ” thu gọn. Xem bảng tình huống trong `THAY-DOI-2.8.0.md` của bộ phát hành.

## Đóng gói và cài

Hoàn thiện các tệp được phiếu tham chiếu, cập nhật `KIEM-KE.json` với mã băm đúng cho gói. Không đưa mật khẩu, khóa, địa chỉ hay đường dẫn cố định của máy vào gói. Trong Quản trị Core, chọn thêm module, đưa gói lên, xem quyền và thay đổi dữ liệu, duyệt cài rồi bật module. Sau đó Admin gắn quy trình đã áp dụng vào nút và ghép kết quả với ngăn. Kiểm thử với dữ liệu DEMO trước khi đưa vào sử dụng.
