# FILE 1: file.py
# Các hàm làm việc với file dữ liệu KhachHang.txt
# Dòng đầu là tên cột, mỗi dòng sau là 1 khách hàng, các trường cách nhau bằng dấu |
import os

# Luôn dùng file nằm CẠNH file code này, không phụ thuộc thư mục đang chạy lệnh
# (trước đây dùng đường dẫn tương đối nên chạy từ thư mục khác sẽ đọc nhầm file rỗng)
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "KhachHang.txt")
FIELDNAMES = ["MaKH", "HoTen", "CCCD_HC", "SDT", "Email", "DiaChi", "QuocTich"]
DONG_TIEU_DE = "|".join(FIELDNAMES)


def khoitaofile():
    """Nếu file chưa tồn tại thì tạo mới và ghi dòng tiêu đề."""
    try:
        f = open(FILE_NAME, "r", encoding="utf-8-sig")
        f.close()
    except FileNotFoundError:
        f = open(FILE_NAME, "w", encoding="utf-8")
        f.write(DONG_TIEU_DE + "\n")
        f.close()
        print("Đã khởi tạo file", FILE_NAME)
    print("Dữ liệu được lưu tại:", FILE_NAME)


def doc_du_lieu():
    """Đọc file, trả về danh sách khách hàng. Mỗi khách hàng là 1 từ điển."""
    data = []
    # utf-8-sig: đọc được cả file có BOM (lưu từ Notepad/Excel)
    f = open(FILE_NAME, "r", encoding="utf-8-sig")
    lines = f.readlines()
    f.close()
    for so_dong in range(len(lines)):
        dong = lines[so_dong].strip()
        # bỏ qua dòng trống và dòng tiêu đề (không phụ thuộc vị trí dòng)
        if dong == "" or dong == DONG_TIEU_DE:
            continue
        values = dong.split("|")
        if len(values) == len(FIELDNAMES):
            kh = {}
            for i in range(len(FIELDNAMES)):
                kh[FIELDNAMES[i]] = values[i].strip()
            data.append(kh)
        else:
            # báo lỗi rõ ràng thay vì bỏ qua âm thầm
            print("Cảnh báo: dòng " + str(so_dong + 1) + " có " + str(len(values))
                  + " cột (cần " + str(len(FIELDNAMES)) + "), đã bỏ qua: " + dong)
    return data


def ghi_du_lieu(data):
    """Ghi toàn bộ danh sách khách hàng ra file (ghi đè)."""
    f = open(FILE_NAME, "w", encoding="utf-8")
    f.write(DONG_TIEU_DE + "\n")
    for kh in data:
        dong = []
        for ten in FIELDNAMES:
            dong.append(kh[ten])
        f.write("|".join(dong) + "\n")
    f.close()
