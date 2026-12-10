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


# ---------- CÁC HÀM KIỂM TRA (dùng chung cho thêm và cập nhật khách hàng) ----------
# Mỗi hàm trả về "" nếu hợp lệ, ngược lại trả về câu báo lỗi.

def kiem_tra_ten(ten):
    """HoTen: không trống, không chứa số, phải đầy đủ họ và tên (ít nhất 2 từ)."""
    if not ten.replace(" ", "").isalpha():
        return "Họ tên không được để trống, không chứa số hoặc ký tự đặc biệt."
    if len(ten.split()) < 2:
        return "Hãy nhập đầy đủ họ và tên."
    return ""


def kiem_tra_cccd(data, cccd, ma_hien_tai=""):
    """CCCD_HC: chỉ gồm đúng 12 chữ số (không chữ cái, không ký tự đặc biệt), không trùng."""
    if len(cccd) != 12 or not (cccd.isdigit() and cccd.isascii()):
        return "CCCD phải gồm đúng 12 chữ số, không có chữ cái hoặc ký tự đặc biệt."
    for kh in data:
        if kh["CCCD_HC"] == cccd and kh["MaKH"] != ma_hien_tai:
            return "Số CCCD này đã tồn tại."
    return ""


def kiem_tra_sdt(sdt):
    """SDT: chỉ gồm chữ số, dài 10 số, bắt đầu bằng 0."""
    if sdt.isdigit() and sdt.isascii() and len(sdt) == 10 and sdt[0] == "0":
        return ""
    return "SĐT gồm 10 chữ số và bắt đầu bằng 0."


def kiem_tra_email(email):
    """Email: được để trống; nếu nhập thì phải đúng dạng abc@gmail.com."""
    if email == "":
        return ""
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


def kiem_tra_quoc_tich(quoc_tich):
    """QuocTich: chỉ gồm chữ cái (được có dấu cách giữa các từ, VD: Viet Nam)."""
    if not quoc_tich.replace(" ", "").isalpha():
        return "Quốc tịch không được để trống, chỉ gồm chữ cái (không chữ số, không ký tự đặc biệt)."
    return ""


# ---------- CÁC HÀM NHẬP TAY (nhập sai thì báo lỗi và nhập lại) ----------
def nhap_ten():
    while True:
        ten = " ".join(input("Họ và tên: ").split())
        loi = kiem_tra_ten(ten)
        if loi == "":
            return ten.title()
        print("Sai! " + loi)


def nhap_cccd(data, ma_hien_tai=""):
    while True:
        cccd = input("Số CCCD (12 chữ số): ").strip()
        loi = kiem_tra_cccd(data, cccd, ma_hien_tai)
        if loi == "":
            return cccd
        print("Sai! " + loi)


def nhap_sdt():
    while True:
        sdt = input("Số điện thoại: ").strip()
        loi = kiem_tra_sdt(sdt)
        if loi == "":
            return sdt
        print("Sai! " + loi)


def nhap_email():
    while True:
        email = input("Email (không có thì bấm Enter): ").strip().lower()
        loi = kiem_tra_email(email)
        if loi == "":
            return email
        print("Sai! " + loi)


def nhap_khong_rong(ten_truong):
    """Dùng cho DiaChi: không được để trống."""
    while True:
        s = " ".join(input(ten_truong + ": ").split()).replace("|", "-")
        if s != "":
            return s
        print("Sai! Không được để trống.")


def nhap_quoc_tich():
    while True:
        qt = " ".join(input("Quốc tịch: ").split())
        loi = kiem_tra_quoc_tich(qt)
        if loi == "":
            return qt
        print("Sai! " + loi)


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
    '''Nhập thông tin khách hàng từ bàn phím.
    Mỗi thông tin nhập sai thì báo lỗi và yêu cầu nhập lại.
    Nhập đủ 7 thông tin hợp lệ thì lưu vào file KhachHang.txt.
    '''
    data = doc_du_lieu()
    kh = {}
    print("\n=== NHẬP THÔNG TIN KHÁCH HÀNG MỚI ===")
    try:
        while True:
            ma_kh = input("Nhập mã khách hàng (VD: KH001): ").strip().upper()
            if len(ma_kh) > 2 and ma_kh[:2] == "KH" and ma_kh[2:].isdigit():
                if any(k["MaKH"] == ma_kh for k in data):
                    print("Mã khách hàng đã tồn tại. Vui lòng nhập lại.")
                else:
                    kh["MaKH"] = ma_kh
                    break
            else:
                print("Mã khách hàng phải có dạng KH + chữ số (VD: KH1, KH001). Vui lòng nhập lại.")
        while True:
            ho_ten = " ".join(input("Nhập họ tên khách hàng: ").split())
            if ho_ten.replace(" ", "").isalpha() and len(ho_ten.split()) >= 2:
                kh["HoTen"] = ho_ten.title()
                break
            else:
                print("Họ tên phải đầy đủ họ và tên, chỉ gồm chữ cái. Vui lòng nhập lại.")
        while True:
            cccd = input("Nhập số CCCD (12 chữ số): ").strip()
            if len(cccd) == 12 and cccd.isdigit():
                if any(k["CCCD_HC"] == cccd for k in data):
                    print("Số CCCD đã tồn tại. Vui lòng nhập lại.")
                else:
                    kh["CCCD_HC"] = cccd
                    break
            else:
                print("CCCD phải gồm đúng 12 chữ số. Vui lòng nhập lại.")
        while True:
            sdt = input("Nhập số điện thoại: ").strip()
            if len(sdt) == 10 and sdt.isdigit() and sdt[0] == "0":
                kh["SDT"] = sdt
                break
            else:
                print("Số điện thoại phải gồm 10 chữ số và bắt đầu bằng 0. Vui lòng nhập lại.")
        while True:
            email = input("Nhập email (không có thì bấm Enter): ").strip().lower()
            loi = kiem_tra_email(email)
            if loi == "":
                kh["Email"] = email
                break
            else:
                print(loi + " Vui lòng nhập lại.")
        while True:
            dia_chi = " ".join(input("Nhập địa chỉ: ").split()).replace("|", "-")
            if dia_chi != "":
                kh["DiaChi"] = dia_chi
                break
            else:
                print("Địa chỉ không được để trống. Vui lòng nhập lại.")
        while True:
            quoc_tich = " ".join(input("Nhập quốc tịch: ").split())
            if quoc_tich.replace(" ", "").isalpha():
                kh["QuocTich"] = quoc_tich
                break
            else:
                print("Quốc tịch không được để trống, chỉ gồm chữ cái. Vui lòng nhập lại.")
    except Exception as e:
        print(f"Đã xảy ra lỗi khi nhập thông tin khách hàng: {e}")
        return None
    data.append(kh)
    ghi_du_lieu(data)
    print("\nThêm khách hàng thành công.")
    in_khach(kh)
    print("--------------------")
    print("Tổng số khách hàng hiện có:", len(data))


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
    ma = input("Nhập mã KH cần cập nhật (Enter để hủy): ").strip().upper()
    while ma != "" and tim_vi_tri(data, ma) == -1:
        ma = input("Không tìm thấy. Nhập lại (Enter để hủy): ").strip().upper()
    if ma == "":
        return
    kh = data[tim_vi_tri(data, ma)]
    in_khach(kh)
    while True:
        chon = input("\nSửa: 1.Họ tên 2.CCCD 3.SĐT 4.Email 5.Địa chỉ 6.Quốc tịch 0.Lưu: ").strip()
        if chon == "1":
            kh["HoTen"] = nhap_ten()
        elif chon == "2":
            kh["CCCD_HC"] = nhap_cccd(data, ma)
        elif chon == "3":
            kh["SDT"] = nhap_sdt()
        elif chon == "4":
            kh["Email"] = nhap_email()
        elif chon == "5":
            kh["DiaChi"] = nhap_khong_rong("Địa chỉ")
        elif chon == "6":
            kh["QuocTich"] = nhap_quoc_tich()
        elif chon == "0":
            break
        else:
            print("Lựa chọn không hợp lệ!")
    ghi_du_lieu(data)
    print("Đã cập nhật khách hàng", ma)
    in_khach(kh)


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
