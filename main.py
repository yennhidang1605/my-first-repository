# FILE 3: main.py   (chạy chương trình bằng lệnh: python main.py)
# Hiển thị menu và gọi các hàm tương ứng
from file import khoitaofile
from quanlikhachhang import (them_khach_hang, xoa_khach_hang, cap_nhat_khach_hang,
                             tim_kiem_khach_hang, xem_danh_sach)


def main():
    khoitaofile()
    while True:
        print("\n===== QUẢN LÝ KHÁCH HÀNG - KHÁCH SẠN MƯỜNG THANH =====")
        print("1. Thêm khách hàng")
        print("2. Xóa khách hàng")
        print("3. Cập nhật thông tin khách hàng")
        print("4. Tìm kiếm thông tin khách hàng")
        print("5. Xem danh sách khách hàng")
        print("0. Thoát chương trình")
        chuc_nang = input("Nhập lựa chọn: ").strip()

        if chuc_nang == "1":
            them_khach_hang()
        elif chuc_nang == "2":
            xoa_khach_hang()
        elif chuc_nang == "3":
            cap_nhat_khach_hang()
        elif chuc_nang == "4":
            tim_kiem_khach_hang()
        elif chuc_nang == "5":
            xem_danh_sach()
        elif chuc_nang == "0":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại.")


if __name__ == "__main__":
    main()
