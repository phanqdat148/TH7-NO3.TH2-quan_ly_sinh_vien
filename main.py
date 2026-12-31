
from quan_ly_du_lieu import them_sinh_vien, tim_sinh_vien
from xu_ly_sinh_vien import (
    hien_thi_danh_sach,
    cap_nhat_sinh_vien,
    xoa_sinh_vien
)


def hien_thi_menu():
    """
    Hiển thị menu chức năng quản lý sinh viên.

    Returns:
        None
    """
    print("\n========== QUẢN LÝ SINH VIÊN ==========")
    print("1. Thêm sinh viên")
    print("2. Hiển thị danh sách sinh viên")
    print("3. Tìm kiếm sinh viên")
    print("4. Cập nhật sinh viên")
    print("5. Xóa sinh viên")
    print("0. Thoát chương trình")
    print("=======================================")


def main():
    """
    Hàm chính điều khiển chương trình quản lý sinh viên.

    Returns:
        None
    """
    danh_sach = []

    while True:
        hien_thi_menu()
        lua_chon = input("Nhập lựa chọn của bạn: ").strip()

        if lua_chon == "1":
            them_sinh_vien(danh_sach)

        elif lua_chon == "2":
            hien_thi_danh_sach(danh_sach)

        elif lua_chon == "3":
            ma_sv = input("Nhập mã sinh viên cần tìm: ").strip()
            sinh_vien = tim_sinh_vien(danh_sach, ma_sv)

            if sinh_vien:
                print("Thông tin sinh viên:", sinh_vien)
            else:
                print("Không tìm thấy sinh viên!")

        elif lua_chon == "4":
            ma_sv = input("Nhập mã sinh viên cần cập nhật: ").strip()
            cap_nhat_sinh_vien(danh_sach, ma_sv)

        elif lua_chon == "5":
            ma_sv = input("Nhập mã sinh viên cần xóa: ").strip()
            xoa_sinh_vien(danh_sach, ma_sv)

        elif lua_chon == "0":
            print("Đã thoát chương trình. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại.")


if __name__ == "__main__":
    main()

