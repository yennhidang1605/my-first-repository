# FILE 2: quanlikhachhang.py
# Các hàm nhập, kiểm tra dữ liệu và 4 chức năng: thêm, xóa, cập nhật, tìm kiếm
import difflib
from file import doc_du_lieu, ghi_du_lieu, FILE_NAME

# Các tên miền email phổ biến, dùng để phát hiện gõ sai (VD: gamil.com)
TEN_MIEN_PHO_BIEN = ["gmail.com", "yahoo.com", "yahoo.com.vn", "outlook.com",
                     "hotmail.com", "icloud.com", "live.com", "mail.com"]


def tim_vi_tri(data, ma):
    """Trả về vị trí của khách hàng có mã ma trong danh sách, không có thì trả về -1."""
    for i in range(len(data)):
        if data[i]["MaKH"] == ma:
            return i
    return -1


# ---------- CÁC HÀM NHẬP (nhập sai thì báo lỗi và nhập lại) ----------
def nhap_ma(data):
    """MaKH: dạng KH + 3 chữ số, không trùng."""
    while True:
        ma = input("Mã khách hàng (VD: KH001): ").strip().upper()
        if len(ma) != 5 or ma[:2] != "KH" or not ma[2:].isdigit():
            print("Sai! Mã phải có dạng KH + 3 chữ số.")
        elif tim_vi_tri(data, ma) != -1:
            print("Sai! Mã khách hàng đã tồn tại.")
        else:
            return ma


def nhap_ten():
    """HoTen: không trống, không chứa số, phải đầy đủ họ và tên (ít nhất 2 từ)."""
    while True:
        ten = input("Họ và tên: ").strip()
        if not ten.replace(" ", "").isalpha():
            print("Sai! Họ tên không được để trống, không chứa số hoặc ký tự đặc biệt.")
        elif len(ten.split()) < 2:
            print("Sai! Hãy nhập đầy đủ họ và tên.")
        else:
            return " ".join(ten.split()).title()


def nhap_cccd(data, ma_hien_tai=""):
    """CCCD_HC: CCCD gồm 12 số hoặc hộ chiếu gồm 6-9 chữ/số, không trùng khách khác."""
    while True:
        cccd = input("Số CCCD / Hộ chiếu: ").strip().upper()
        if cccd.isdigit():
            hop_le = len(cccd) == 12
        else:
            hop_le = cccd.isalnum() and 6 <= len(cccd) <= 9
        trung = False
        for kh in data:
            if kh["CCCD_HC"] == cccd and kh["MaKH"] != ma_hien_tai:
                trung = True
        if not hop_le:
            print("Sai! CCCD gồm 12 số, hộ chiếu gồm 6-9 chữ/số.")
        elif trung:
            print("Sai! Số này đã tồn tại.")
        else:
            return cccd


def nhap_sdt():
    """SDT: chỉ gồm chữ số, dài 10 số, bắt đầu bằng 0."""
    while True:
        sdt = input("Số điện thoại: ").strip()
        if sdt.isdigit() and len(sdt) == 10 and sdt[0] == "0":
            return sdt
        print("Sai! SĐT gồm 10 chữ số và bắt đầu bằng 0.")


def kiem_tra_email(email):
    """Trả về "" nếu email hợp lệ, ngược lại trả về câu báo lỗi."""
    if " " in email:
        return "Email không được chứa khoảng trắng."
    if email.count("@") != 1:
        return "Email phải có đúng 1 dấu @ (VD: abc@gmail.com)."
    ten, mien = email.split("@")
    if ten == "" or mien == "":
        return "Email phải có tên trước và tên miền sau dấu @."
    for ch in email:
        if not (ch.isascii() and (ch.isalnum() or ch in "@._+-")):
            return "Email chỉ gồm chữ không dấu, số và các ký tự . _ + -"
    if ".." in email or ten[0] == "." or ten[-1] == "." or mien[0] == "." or mien[-1] == ".":
        return "Email đặt dấu chấm sai chỗ."
    duoi = mien.split(".")[-1]
    if "." not in mien or len(duoi) < 2 or not duoi.isalpha():
        return "Tên miền phải có đuôi ít nhất 2 chữ cái (VD: .com, .vn)."
    # Phát hiện gõ sai tên miền phổ biến, VD: gamil.com -> gmail.com
    if mien not in TEN_MIEN_PHO_BIEN:
        giong = difflib.get_close_matches(mien, TEN_MIEN_PHO_BIEN, n=1, cutoff=0.8)
        if giong:
            return "Tên miền '" + mien + "' có vẻ gõ sai (ý bạn là '" + giong[0] + "')."
    return ""


def nhap_email():
    """Email: có thể để trống, nếu nhập thì phải đúng dạng abc@gmail.com."""
    while True:
        email = input("Email (không có thì bấm Enter): ").strip().lower()
        if email == "":
            return email
        loi = kiem_tra_email(email)
        if loi == "":
            return email
        print("Sai! " + loi)


def nhap_khong_rong(ten_truong):
    """Dùng cho DiaChi, QuocTich: không được để trống."""
    while True:
        s = input(ten_truong + ": ").strip().replace("|", "-")
        if s != "":
            return s
        print("Sai! Không được để trống.")


# ---------- HIỂN THỊ ----------
def in_khach(kh):
    print("--------------------")
    print("MaKH     :", kh["MaKH"])
    print("HoTen    :", kh["HoTen"])
    print("CCCD_HC  :", kh["CCCD_HC"])
    print("SDT      :", kh["SDT"])
    print("Email    :", kh["Email"])
    print("DiaChi   :", kh["DiaChi"])
    print("QuocTich :", kh["QuocTich"])


def xem_danh_sach():
    data = doc_du_lieu()
    if len(data) == 0:
        print("Chưa có khách hàng nào.")
        return
    for kh in data:
        in_khach(kh)
    print("--------------------")
    print("Tổng cộng:", len(data), "khách hàng.")


# ---------- a. THÊM KHÁCH HÀNG ----------
def them_khach_hang():
    while True:
        data = doc_du_lieu()
        print("\n=== NHẬP THÔNG TIN KHÁCH HÀNG MỚI ===")
        kh = {
            "MaKH": nhap_ma(data),
            "HoTen": nhap_ten(),
            "CCCD_HC": nhap_cccd(data),
            "SDT": nhap_sdt(),
            "Email": nhap_email(),
            "DiaChi": nhap_khong_rong("Địa chỉ"),
            "QuocTich": nhap_khong_rong("Quốc tịch"),
        }
        data.append(kh)
        try:
            ghi_du_lieu(data)
        except OSError:
            print("Lỗi: không ghi được file (có thể file đang mở ở chương trình khác).")
            return
        print("\n>>> THÊM KHÁCH HÀNG THÀNH CÔNG!")
        in_khach(kh)
        print("--------------------")
        print("Tổng số khách hàng hiện có:", len(data))
        print("Đã lưu vào file:", FILE_NAME)

        tiep = input("\nThêm khách hàng khác? (c/k): ").strip().lower()
        if tiep != "c":
            print("(Chọn 5 ở menu chính để xem danh sách khách hàng)")
            return


# ---------- b. XÓA KHÁCH HÀNG ----------
def xoa_khach_hang():
    data = doc_du_lieu()
    ma = input("Nhập mã khách hàng cần xóa: ").strip().upper()
    vi_tri = tim_vi_tri(data, ma)
    if vi_tri == -1:
        print("Không tìm thấy khách hàng với mã này.")
        return
    in_khach(data[vi_tri])
    xac_nhan = input("Bạn chắc chắn muốn xóa? (c/k): ").strip().lower()
    if xac_nhan == "c":
        data.pop(vi_tri)
        ghi_du_lieu(data)
        print("Đã xóa khách hàng", ma)
    else:
        print("Đã hủy xóa.")


# ---------- c. CẬP NHẬT THÔNG TIN KHÁCH HÀNG ----------
def cap_nhat_khach_hang():
    data = doc_du_lieu()
    ma = input("Nhập mã khách hàng cần cập nhật: ").strip().upper()
    vi_tri = tim_vi_tri(data, ma)
    if vi_tri == -1:
        print("Không tìm thấy khách hàng với mã này.")
        return
    in_khach(data[vi_tri])
    print("Nhập thông tin mới (mã khách hàng giữ nguyên):")
    data[vi_tri] = {
        "MaKH": ma,
        "HoTen": nhap_ten(),
        "CCCD_HC": nhap_cccd(data, ma),
        "SDT": nhap_sdt(),
        "Email": nhap_email(),
        "DiaChi": nhap_khong_rong("Địa chỉ"),
        "QuocTich": nhap_khong_rong("Quốc tịch"),
    }
    ghi_du_lieu(data)
    print("Đã cập nhật khách hàng", ma)


# ---------- d. TÌM KIẾM THÔNG TIN KHÁCH HÀNG ----------
def tim_kiem_khach_hang():
    data = doc_du_lieu()
    tu_khoa = input("Nhập từ khóa cần tìm (mã, tên, CCCD, SĐT...): ").strip().lower()
    dem = 0
    for kh in data:
        tat_ca = (kh["MaKH"] + " " + kh["HoTen"] + " " + kh["CCCD_HC"] + " " + kh["SDT"]
                  + " " + kh["Email"] + " " + kh["DiaChi"] + " " + kh["QuocTich"])
        if tu_khoa in tat_ca.lower():
            in_khach(kh)
            dem = dem + 1
    if dem == 0:
        print("Không tìm thấy khách hàng nào.")
    else:
        print("Tìm thấy", dem, "khách hàng.")
