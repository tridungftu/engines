"""Dựng dữ liệu DEMO từ literal, không dùng bộ đọc làm đáp án."""

from pathlib import Path
import hashlib
import json
import re

THU_MUC = Path(__file__).resolve().parent / "demo/hd-p78"
MAU = '''<?xml version="1.0" encoding="UTF-8"?>
<!-- DEMO tự dựng từ đặc tả công bố; mọi tên, MST, mã CQT và chữ ký đều giả. -->
<HDon>
  <DLHDon Id="DEMO-HDON-456">
    <TTChung>
      <PBan>2.1.0</PBan><THDon>HÓA ĐƠN GIÁ TRỊ GIA TĂNG DEMO</THDon>
      <KHMSHDon>1</KHMSHDon><KHHDon>C26TDM</KHHDon><SHDon>0000456</SHDon><NLap>2026-10-30</NLap>
      <DVTTe>VND</DVTTe><HTTToan>Chuyển khoản DEMO</HTTToan><MSTTCGP>0100000099</MSTTCGP>
    </TTChung>
    <NDHDon>
      <NBan><Ten>Công ty DEMO Ánh Dương</Ten><MST>0100000001</MST><DChi>Số 1 đường DEMO, phường DEMO, Hà Nội</DChi></NBan>
      <NMua><Ten>Công ty DEMO Bình Minh</Ten><MST>0100000002</MST><DChi>Số 2 đường DEMO, phường DEMO, Đà Nẵng</DChi></NMua>
      <DSHHDVu><HHDVu><TChat>1</TChat><STT>1</STT><MHHDVu>DEMO-01</MHHDVu><THHDVu>Dịch vụ tư vấn DEMO</THHDVu><DVTinh>Gói</DVTinh><SLuong>0002.000000</SLuong><DGia>500000.000000</DGia><TLCKhau>0.0000</TLCKhau><STCKhau>0.000000</STCKhau><ThTien>001000000.000000</ThTien><TSuat>10%</TSuat></HHDVu></DSHHDVu>
      <TToan>
        <THTTLTSuat><LTSuat><TSuat>10%</TSuat><ThTien>001000000.000000</ThTien><TThue>000100000.000000</TThue></LTSuat></THTTLTSuat>
        <TgTCThue>001000000.000000</TgTCThue><TgTThue>000100000.000000</TgTThue><TTCKTMai>0.000000</TTCKTMai><TgTTTBSo>001100000.000000</TgTTTBSo><TgTTTBChu>Một triệu một trăm nghìn đồng DEMO</TgTTTBChu>
      </TToan>
    </NDHDon>
    <TTKhac><TTin><TTruong>Nhãn DEMO</TTruong><KDLieu>string</KDLieu><DLieu>Hoàn toàn giả DEMO</DLieu></TTin></TTKhac>
  </DLHDon>
  <MCCQT>00000000000000000000000000000000DE</MCCQT>
  <DLQRCode>DEMO-QR-KHONG-DUNG-THANH-TOAN</DLQRCode>
  <DSCKS><NBan><ds:Signature xmlns:ds="http://www.w3.org/2000/09/xmldsig#" Id="DEMO-SIGNATURE"><ds:SignedInfo><ds:CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315"/><ds:SignatureMethod Algorithm="http://www.w3.org/2001/04/xmldsig-more#rsa-sha256"/><ds:Reference URI="#DEMO-HDON-456"><ds:DigestMethod Algorithm="http://www.w3.org/2001/04/xmlenc#sha256"/><ds:DigestValue>REVNTw==</ds:DigestValue></ds:Reference></ds:SignedInfo><ds:SignatureValue>REVNTy1LSF9PTkctUEhBSS1DSFUtS1k=</ds:SignatureValue><ds:KeyInfo><ds:X509Data><ds:X509Certificate>REVNTy1DSEFUX0dJQQ==</ds:X509Certificate></ds:X509Data></ds:KeyInfo></ds:Signature></NBan></DSCKS>
</HDon>
'''


def tao_mau():
    THU_MUC.mkdir(parents=True, exist_ok=True)
    mau = {"tt78-co-ma-DEMO.xml": MAU}
    mau["tt78-khong-ma-DEMO.xml"] = re.sub(r"\s*<(MCCQT|DLQRCode|DSCKS)>.*?</\1>", "", MAU, flags=re.S).replace("C26TDM", "K26TDM")
    row = '<HHDVu><TChat>1</TChat><STT>2</STT><MHHDVu>DEMO-02</MHHDVu><THHDVu>Hàng hóa DEMO thuế năm phần trăm</THHDVu><DVTinh>Cái</DVTinh><SLuong>1</SLuong><DGia>200000</DGia><ThTien>200000</ThTien><TSuat>5%</TSuat></HHDVu>'
    multi = MAU.replace('</DSHHDVu>', row + '</DSHHDVu>').replace('</THTTLTSuat>', '<LTSuat><TSuat>5%</TSuat><ThTien>200000</ThTien><TThue>10000</TThue></LTSuat></THTTLTSuat>')
    for tag, value in (("TgTCThue", "1200000.000000"), ("TgTThue", "110000.000000"), ("TgTTTBSo", "1310000.000000"), ("TgTTTBChu", "Một triệu ba trăm mười nghìn đồng DEMO")):
        multi = re.sub(fr'<{tag}>.*?</{tag}>', f'<{tag}>{value}</{tag}>', multi)
    mau["tt78-nhieu-thue-DEMO.xml"] = multi
    discount = MAU.replace('<TLCKhau>0.0000', '<TLCKhau>10.0000').replace('<STCKhau>0.000000','<STCKhau>100000.000000')
    discount = discount.replace('001000000.000000', '000900000.000000').replace('000100000.000000','000090000.000000').replace('001100000.000000','000990000.000000').replace('<TTCKTMai>0.000000','<TTCKTMai>100000.000000')
    discount = discount.replace('Một triệu một trăm nghìn đồng DEMO', 'Chín trăm chín mươi nghìn đồng DEMO')
    mau["tt78-chiet-khau-DEMO.xml"] = discount
    usd = MAU.replace('<DVTTe>VND</DVTTe>', '<DVTTe>USD</DVTTe><TGia>025000.00</TGia>')
    usd = usd.replace('500000.000000','0005.500000').replace('001000000.000000','0011.000000').replace('000100000.000000','0001.100000').replace('001100000.000000','0012.100000')
    mau["tt78-ngoai-te-DEMO.xml"] = usd.replace('Một triệu một trăm nghìn đồng DEMO', 'Mười hai đô la Mỹ và mười cent DEMO')
    for name, kind in (("thay-the", "1"), ("dieu-chinh", "2")):
        relation = f'<TTHDLQuan><TCHDon>{kind}</TCHDon><LHDCLQuan>1</LHDCLQuan><KHMSHDCLQuan>1</KHMSHDCLQuan><KHHDCLQuan>C26TDM</KHHDCLQuan><SHDCLQuan>0000123</SHDCLQuan><NLHDCLQuan>2026-10-20</NLHDCLQuan><GChu>Hóa đơn liên quan DEMO</GChu></TTHDLQuan>'
        mau[f"tt78-{name}-DEMO.xml"] = MAU.replace('</TTChung>', relation + '</TTChung>')
    mau["tt78-phien-ban-moi-DEMO.xml"] = MAU.replace('2.1.0', '2.1.1')
    # Chỉ mẫu có mã giữ số 0 đầu làm ca biên đọc nguồn, không coi là mẫu chuẩn phát hành.
    cac_the_so = "SLuong|DGia|ThTien|TThue|TgTCThue|TgTThue|TgTTTBSo|TGia"
    for name in mau:
        if name != "tt78-co-ma-DEMO.xml":
            mau[name] = re.sub(fr"<({cac_the_so})>(-?)([0-9]+)(\.[0-9]+)?</\1>",
                               lambda m: f"<{m[1]}>{m[2]}{m[3].lstrip('0') or '0'}{m[4] or ''}</{m[1]}>", mau[name])
    for name, xml in mau.items():
        (THU_MUC / name).write_text(xml, encoding="utf-8", newline="\n")
    # Hai fixture gửi Core giả, giữ cùng bytes với bản ngoài gói.
    goi = THU_MUC.parents[2] / 'goi/e_hoa_don/demo'
    for name in ('tt78-co-ma-DEMO.xml', 'tt78-ngoai-te-DEMO.xml'):
        (goi / name).write_bytes((THU_MUC / name).read_bytes())
    (THU_MUC / 'bam-mau.json').write_text(json.dumps({name: hashlib.sha256((THU_MUC / name).read_bytes()).hexdigest() for name in mau}, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    tao_mau()
