# SDK 2.8.0 — ghi chú thay đổi

**Nháp — chờ Anh duyệt phát hành**

SDK **2.8.0** bổ sung cửa cho module, kế thừa SDK 2.7.0. Đây là gói chuẩn bị để lead trình Anh; chưa phát hành.

## Thêm mới

### Ngữ cảnh và hợp đồng quyền

- `yeu_cau['ngu_canh']` của hàm HTTP và `su_kien['ngu_canh']` của callback `quy_trinh.xong` / `quy_trinh.loi` có thêm `vai_module` và `hop_dong_quyen="cd44"`, do Core cấp. `vai_module` là `ADMIN_MODULE`, `NGUOI_DUNG` hoặc `None` khi không có vai.
- Phản hồi thao tác kênh `danh_tinh.hien_tai` cũng bổ sung hai khóa trên. Trong hàm xử lý, đọc chúng từ `ngu_canh` Core đã kiểm; không lấy vai từ thân yêu cầu do người dùng gửi.
- Runtime module luôn dùng `sdk_core` của Core. Đóng kèm một SDK khác trong gói module không thay runtime do Core cấp.
- Core kiểm thành viên module; **module tự kiểm quyền hành động và pháp nhân** theo CĐ-44. Ví dụ bật nhánh tự kiểm theo hợp đồng, với `tu_kiem_quyen` và `LoiNghiepVu` do module định nghĩa:

```python
def danh_sach(sdk, yeu_cau):
    ngu_canh = yeu_cau['ngu_canh']
    if ngu_canh.get('hop_dong_quyen') == 'cd44':
        tu_kiem_quyen(ngu_canh, 'ho_so.xem')
    return sdk.ngan('ho_so').doc()
```

### Đọc ngăn chung trong backend

`sdk.ngan_chung.doc(ma_bang, loc=None, sau=None, gioi_han=50)` → `{'dong': [...], 'tiep': UUID_hoac_None}`.

Manifest v2 có khóa tùy chọn `ngan_chung_doc`: danh sách mã bảng đã được Admin Core duyệt khi cài. Mã bảng không kèm tiền tố `chung.`. Khai `ngan_chung.doc` trong `hanh_dong[].sdk_dung` hoặc `nut[].sdk_dung` của hàm sử dụng. Ví dụ các phần khai báo (giữ các trường khác của gói):

```json
{"ngan_chung_doc":["demo_danh_muc"]}
```

```json
{"sdk_dung":["ngan_chung.doc"]}
```

`loc` lọc bằng theo cột thường; `gioi_han` từ 1–100; `sau` là UUID con trỏ `tiep` của trang trước. Dữ liệu chung toàn tập đoàn, không lọc theo chiều pháp nhân. Core kiểm bảng đã được duyệt, thành viên hiện tại và ghi kiểm toán lượt đọc.

```python
def doc_danh_muc(sdk, yeu_cau):
    # Tự kiểm quyền nghiệp vụ trước khi đọc.
    return sdk.ngan_chung.doc('demo_danh_muc', loc={'ma': 'DEMO'},
                              sau=None, gioi_han=50)
```

### Đọc và ghi tệp trong backend

- `sdk.tep.doc(tep_id)` → `{'tep_id', 'ten', 'mime', 'kich_thuoc', 'du_lieu': bytes}`: chỉ đọc tệp thuộc chính module; Core kiểm thành viên, ghi kiểm toán; SDK kiểm kích thước và SHA-256.
- `sdk.tep.ghi(ten, mime, du_lieu)` → `{'tep_id', 'ten', 'mime'}`: `du_lieu` phải là `bytes`, tối đa **20 MiB** (20.971.520 byte), cùng trần với đọc tệp. Tên sau chuẩn hóa NFC không rỗng, tối đa **240 ký tự**, không chứa ký tự đường dẫn `/`, `\`, `:`, ký tự điều khiển, và không là `.` hay `..`. MIME có dạng `type/subtype`; Core nhận dạng lại từ nội dung và dùng MIME Core nhận được nếu khác khai báo.
- Dùng lại khóa gói `"tep": true`; khai `tep.doc`, `tep.ghi` trong `sdk_dung` của hành động hoặc nút cần dùng. Core tự tạo tài liệu loại `tep_module` cùng giao dịch ghi tệp; màn tải được qua `sdk.tep.tai_tep(tep_id)`. Có kiểm toán, không cần module tự tạo tài liệu để gắn tệp.

```json
{"tep":true}
```

```json
{"sdk_dung":["tep.doc","tep.ghi"]}
```

```python
def tao_ban_sao(sdk, yeu_cau):
    # Tự kiểm quyền nghiệp vụ trước khi đọc/ghi.
    tep = sdk.tep.doc(yeu_cau['than']['tep_id'])
    return sdk.tep.ghi('ban-sao-demo.txt', tep['mime'], tep['du_lieu'])
```

### Hàm hai bước `HaiBuoc` (C-TNE-08)

Hành động/nút khai ghi vào Core (`tep.ghi`, `ngan_core.them/sua/ghi_lo`) chạy phần ghi Core trước giao dịch module, nên hàm một bước không có `sdk.ngan`. Thêm `HaiBuoc(truoc, trong)` (`from kho_tri_thuc_sdk.module_runtime import HaiBuoc`): `truoc(sdk, du_lieu)` ghi Core trước giao dịch, `trong(sdk, du_lieu, ket_qua_truoc)` ghi ngăn module trong giao dịch. Hàm một bước giữ nguyên hành vi; dùng `sdk.ngan` ở bước trước thì nhật ký module ghi `SDK_NGAN_TRUOC_GIAO_DICH`. Chi tiết và ví dụ: `module/HUONG-DAN-VIET-MODULE.md`.

Bổ sung tùy chọn `HaiBuoc(truoc, trong, kiem=None)` cho cả hành động và nút. `kiem(sdk, du_lieu)` đọc ngăn ma trận quyền của module bằng `sdk.ngan` trước khi ghi Core. Với hành động/nút khai ghi Core, bước này chạy trong giao dịch module **READ ONLY** ngắn, đóng xong mới chạy `truoc`: ghi ngăn bị CSDL từ chối; ghi Core báo `XUNG_DOT`. Giá trị trả về bị bỏ qua. Lỗi nghiệp vụ đã đăng ký (`loi_nghiep_vu` + `ma_loi`) trả lỗi theo khai báo và không chạy `truoc`/`trong`; lỗi khác tiếp tục nổi lên. Nên kiểm lại quyền ở đầu `trong` vì quyền có thể đổi giữa hai giao dịch. Không khai ghi Core thì `kiem`, `truoc`, `trong` chạy trong cùng giao dịch module thường. Bỏ `kiem`/để `None` giữ tương thích; không đổi số phiên bản SDK. Ví dụ kiểm ma trận quyền: `module/HUONG-DAN-VIET-MODULE.md`, mục `HaiBuoc`.

### Màn module

`hienThi(phan_tu, tuy_chon)` nhận thêm `tuy_chon.vai_module`, `tuy_chon.hop_dong_quyen` từ máy chủ. `tuy_chon.quyen` vẫn giữ để tương thích. Với hợp đồng `cd44`, module tự xác định quyền hành động/pháp nhân và ẩn chức năng tương ứng; backend vẫn phải tự kiểm.

`sdk.phap_nhan.danh_sach({ con_tro, signal } = {})` → Promise trả `{ danh_sach: [{ id, ten, la_demo }], con_tiep, con_tro_tiep }` của phiên đăng nhập, tối đa 100 dòng/trang. Bỏ `con_tro` ở trang đầu; khi `con_tiep` là `true`, truyền `con_tro_tiep` vào `con_tro` để đọc trang sau. `signal` tùy chọn để hủy yêu cầu.

`sdk.phap_nhan.chon(id)` → Promise: tự lật trang kiểm pháp nhân được phép rồi đổi ngữ cảnh và dựng lại màn. Lỗi có thể gặp: `NGU_CANH_DA_DOI` (ngữ cảnh đã đổi), `NGU_CANH_KHONG_HOP_LE` (không thể chọn trong màn này), `PHAP_NHAN_KHONG_HOP_LE` (id không hợp lệ hoặc không thuộc danh sách). Không dùng tiếp SDK/ngữ cảnh cũ sau khi đổi. Khung Core vẫn giữ ô chọn pháp nhân.

```javascript
export async function hienThi(root, tuy_chon) {
  const { sdk, vai_module, hop_dong_quyen } = tuy_chon;
  if (hop_dong_quyen === 'cd44') {
    // Module tự kiểm quyền, dùng vai_module cùng ma trận nghiệp vụ của mình.
  }
  const trang = await sdk.phap_nhan.danh_sach();
  // Khi con_tiep là true, đọc thêm với { con_tro: trang.con_tro_tiep }.
  // Trong sự kiện người dùng chọn một pháp nhân từ danh sách:
  // await sdk.phap_nhan.chon(trang.danh_sach[0].id);
}
```

## Sửa lỗi

- `ds_tep` trả danh sách rỗng khi việc đã xong không có tệp; `viec.theo_doi` gửi phiên bản dữ liệu `1.3`.

## Giao diện (không đổi API)

- Phần tử gốc nơi gói vẽ màn có lớp `plaschem-module`.
- Core áp **kiểu nền Plaschem** cho chữ, tiêu đề, bảng, nút, ô nhập, `details` trong vùng này, với độ ưu tiên 0 (CSS riêng của gói luôn thắng). Kiểu nền không đổi bố cục bảng.
- Danh mục lớp `plaschem-*`, mẫu màn và quy tắc giao diện: `goi-demo/GIAO-DIEN-PLASCHEM.md` trong mã nguồn Core.

## Mã lỗi

Các hàm backend mới ném `kho_tri_thuc_sdk.kenh_khung.LoiKenh`, đọc mã qua thuộc tính `ma`. Cột HTTP là mã tương ứng của hợp đồng; module đổi lỗi sang mã nghiệp vụ đã khai và câu tiếng Việt dễ hiểu. Mã lỗi chỉ hiện trong “Chi tiết hỗ trợ” thu gọn.

| Mã | HTTP | Tình huống |
|---|---:|---|
| `KENH_KHONG_DU_QUYEN` | 403 | Không còn là thành viên, ủy nhiệm không hợp lệ hoặc thao tác chưa khai trong `sdk_dung`. |
| `CHUNG_KHONG_QUYEN` | 403 | Bảng chưa khai trong `ngan_chung_doc` hoặc chưa được Admin duyệt. |
| `CHUNG_KHONG_THAY` | 404 | Bảng không có hoặc đã ngừng dùng. |
| `CHUNG_DAU_VAO` | 400 | Cột lọc không đọc được, `gioi_han` ngoài 1–100 hoặc `sau` sai dạng. |
| `TEP_KHONG_THAY` | 404 | Tệp không có hoặc không thuộc module; không phân biệt hai trường hợp. |
| `TEP_QUA_LON` | 413 | Đọc/ghi tệp quá 20 MiB. |
| `TEP_DAU_VAO` | 400 | Tên rỗng, quá 240 ký tự, sai ký tự; MIME sai dạng hoặc dữ liệu không phải bytes. |
| `LOI_NOI_BO` | 500 | Lỗi khác của Core hoặc phản hồi không hợp lệ. |

## Tương thích

SDK 2.x chỉ thêm: module cũ không khai khóa mới vẫn chạy, chữ ký cũ giữ nguyên. Module dùng cửa mới khai `tuong_thich.sdk: ">=2.8.0 <3.0.0"` và đóng lại gói với các khai báo cần thiết; nâng wheel không tự cấp thêm quyền.

Module dựa `hop_dong_quyen == "cd44"` để bật tự kiểm quyền hành động/pháp nhân. Trên Core cũ, khóa có thể chưa có; giữ nhánh tương thích đã có của module. Trước khi áp cơ chế CĐ-44 lên Core tổng, các module chạy trên đó phải đã triển khai tự kiểm; việc phát hành SDK không thay điều kiện này.

## Yêu cầu Core

Core có mã triển khai K236 + K240, K240b, K261, K262 và đã áp các migration **240, 242, 243 trở lên** theo bộ migration của Core; số 241 bỏ qua theo chỉ đạo lead. Các migration nền 234 (ngăn chung), 237 (tệp module) phải có. Không chỉ nâng wheel trên Core cũ để dùng các cửa mới.

Gói này chờ Anh duyệt phát hành **2.8.0**; bản đang phát hành vẫn là **2.7.0**.
