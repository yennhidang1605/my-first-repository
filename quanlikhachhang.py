# FILE 2: quanlikhachhang.py
# Các hàm nhập, kiểm tra dữ liệu và 4 chức năng: thêm, xóa, cập nhật, tìm kiếm
import os
import difflib
from file import doc_du_lieu, ghi_du_lieu, FILE_NAME

# Thư mục chứa file code này (file Excel đặt cùng thư mục)
THU_MUC = os.path.dirname(os.path.abspath(__file__))

# Các tên miền email phổ biến, dùng để phát hiện gõ sai (VD: gamil.com)
TEN_MIEN_PHO_BIEN = ["gmail.com", "yahoo.com", "yahoo.com.vn", "outlook.com",
                     "hotmail.com", "icloud.com", "live.com", "mail.com"]


def tim_vi_tri(data, ma):
    """Trả về vị trí của khách hàng có mã ma trong danh sách, không có thì trả về -1."""
    for i in range(len(data)):
        if data[i]["MaKH"] == ma:
            return i
    return -1


# ---------- CÁC HÀM KIỂM TRA (dùng chung cho nhập tay và nhập Excel) ----------
# Mỗi hàm trả về "" nếu hợp lệ, ngược lại trả về câu báo lỗi.

def kiem_tra_ma(data, ma):
    """MaKH: dạng KH + 3 chữ số, không trùng."""
    if len(ma) != 5 or ma[:2] != "KH" or not (ma[2:].isdigit() and ma[2:].isascii()):
        return "Mã phải có dạng KH + 3 chữ số."
    if tim_vi_tri(data, ma) != -1:
        return "Mã khách hàng đã tồn tại."
    return ""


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


def kiem_tra_dia_chi(dia_chi):
    """DiaChi: không được để trống."""
    if dia_chi == "":
        return "Địa chỉ không được để trống."
    return ""


def kiem_tra_quoc_tich(quoc_tich):
    """QuocTich: chỉ gồm chữ cái (được có dấu cách giữa các từ, VD: Viet Nam)."""
    if not quoc_tich.replace(" ", "").isalpha():
        return "Quốc tịch không được để trống, chỉ gồm chữ cái (không chữ số, không ký tự đặc biệt)."
    return ""


# ---------- CÁC HÀM NHẬP TAY (nhập sai thì báo lỗi và nhập lại) ----------
def nhap_ma(data):
    while True:
        ma = input("Mã khách hàng (VD: KH001): ").strip().upper()
        loi = kiem_tra_ma(data, ma)
        if loi == "":
            return ma
        print("Sai! " + loi)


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
    """Menu con: chọn nhập tay hoặc nhập từ file Excel."""
    while True:
        print("\n--------- THÊM KHÁCH HÀNG ---------")
        print("1. Nhập tay từng khách hàng")
        print("2. Nhập danh sách khách hàng từ file Excel")
        print("0. Quay lại menu chính")
        chon = input("Chọn (0-2): ").strip()
        if chon == "1":
            them_bang_tay()
        elif chon == "2":
            them_tu_excel()
        elif chon == "0":
            return
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại.")


def them_bang_tay():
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
            "QuocTich": nhap_quoc_tich(),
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
            return


def lay_o_excel(o, cot):
    """Đổi giá trị 1 ô Excel thành chuỗi. Bù số 0 đầu bị Excel làm mất ở CCCD và SĐT."""
    if o is None:
        return ""
    if isinstance(o, float) and o.is_integer():
        o = int(o)
    if isinstance(o, int) and cot == "SDT":
        return str(o).zfill(10)       # 988888888 -> 0988888888
    if isinstance(o, int) and cot == "CCCD_HC":
        return str(o).zfill(12)       # 34000000001 -> 034000000001
    return " ".join(str(o).split())   # bỏ dấu cách thừa và xuống dòng trong ô


def them_tu_excel():
    """Đọc file Excel (dòng 1 là tên cột), kiểm tra từng dòng, lưu các dòng hợp lệ."""
    # Chỉ cần thư viện openpyxl khi dùng chức năng này, các chức năng khác vẫn chạy bình thường
    try:
        from openpyxl import load_workbook
    except ImportError:
        print("Máy chưa cài thư viện đọc Excel. Mở Terminal và chạy lệnh:")
        print("    py -m pip install openpyxl")
        return

    ten_file = input("Tên file Excel (Enter để dùng khach_hang_mau.xlsx): ").strip()
    if ten_file == "":
        ten_file = "khach_hang_mau.xlsx"
    if not ten_file.lower().endswith(".xlsx"):
        ten_file = ten_file + ".xlsx"
    duong_dan = os.path.join(THU_MUC, ten_file)
    if not os.path.exists(duong_dan):
        print("Không tìm thấy file:", duong_dan)
        print("Hãy đặt file Excel cùng thư mục với main.py.")
        return

    try:
        bang = load_workbook(duong_dan, data_only=True).active
        cac_dong = list(bang.iter_rows(values_only=True))
    except Exception as loi:
        print("Lỗi: không mở được file Excel (" + str(loi) + ").")
        return
    if len(cac_dong) == 0:
        print("File Excel đang trống.")
        return

    # Dòng 1 là tên cột, phải có đủ 7 cột
    cac_cot = ["MaKH", "HoTen", "CCCD_HC", "SDT", "Email", "DiaChi", "QuocTich"]
    tieu_de = [lay_o_excel(o, "") for o in cac_dong[0]]
    thieu = [c for c in cac_cot if c not in tieu_de]
    if thieu:
        print("File Excel thiếu cột:", ", ".join(thieu))
        print("Dòng 1 phải có đủ: " + ", ".join(cac_cot))
        return

    data = doc_du_lieu()
    da_xet = list(data)   # khách cũ + khách hợp lệ vừa đọc, để bắt trùng ngay trong file
    hop_le = []
    bao_loi = []

    for so_dong in range(2, len(cac_dong) + 1):
        dong = cac_dong[so_dong - 1]
        o = {}
        for cot in cac_cot:
            o[cot] = lay_o_excel(dong[tieu_de.index(cot)], cot)
        if all(o[cot] == "" for cot in cac_cot):
            continue                                   # bỏ qua dòng trống

        kh = {
            "MaKH": o["MaKH"].upper(),
            "HoTen": o["HoTen"].title(),
            "CCCD_HC": o["CCCD_HC"],
            "SDT": o["SDT"],
            "Email": o["Email"].lower(),
            "DiaChi": o["DiaChi"].replace("|", "-"),
            "QuocTich": o["QuocTich"],
        }
        cac_loi = [
            kiem_tra_ma(da_xet, kh["MaKH"]),
            kiem_tra_ten(kh["HoTen"]),
            kiem_tra_cccd(da_xet, kh["CCCD_HC"]),
            kiem_tra_sdt(kh["SDT"]),
            kiem_tra_email(kh["Email"]),
            kiem_tra_dia_chi(kh["DiaChi"]),
            kiem_tra_quoc_tich(kh["QuocTich"]),
        ]
        cac_loi = [loi for loi in cac_loi if loi != ""]
        if cac_loi:
            bao_loi.append("Dòng " + str(so_dong) + " (" + kh["MaKH"] + "): " + " ".join(cac_loi))
        else:
            hop_le.append(kh)
            da_xet.append(kh)

    print("\nĐã kiểm tra xong file", ten_file)
    print("  - Hợp lệ:", len(hop_le), "khách hàng")
    print("  - Bị lỗi:", len(bao_loi), "dòng (sẽ bị bỏ qua)")
    for dong_loi in bao_loi:
        print("      " + dong_loi)
    if len(hop_le) == 0:
        print("Không có khách hàng hợp lệ nào để lưu.")
        return

    tra_loi = ""
    while tra_loi not in ("c", "k"):
        tra_loi = input("Lưu " + str(len(hop_le)) + " khách hàng hợp lệ? (c/k): ").strip().lower()
    if tra_loi == "k":
        print("Đã hủy, không lưu gì.")
        return

    so_cu = len(data)
    data.extend(hop_le)
    try:
        ghi_du_lieu(data)
    except OSError:
        print("Lỗi: không ghi được file (có thể file đang mở ở chương trình khác).")
        return
    print("\n>>> ĐÃ THÊM", len(hop_le), "KHÁCH HÀNG TỪ FILE EXCEL!")
    print("Số khách hàng:", so_cu, "->", len(data))
    print("Đã lưu vào file:", FILE_NAME)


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
        "QuocTich": nhap_quoc_tich(),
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
