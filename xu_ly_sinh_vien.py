
def hien_thi_danh_sach(danh_sach):
    """
    Hiển thị danh sách sinh viên.

    Args:
        danh_sach (list): Danh sách sinh viên.

    Returns:
        None
    """
    if not danh_sach:
        print("Danh sách sinh viên đang trống!")
        return

    print("\n========== DANH SÁCH SINH VIÊN ==========")
    print("{:<12} {:<25} {:<15} {:<10}".format(
        "Mã SV", "Họ tên", "Lớp", "Điểm TB"
    ))

    for sv in danh_sach:
        print("{:<12} {:<25} {:<15} {:<10.2f}".format(
            sv["ma_sv"],
            sv["ho_ten"],
            sv["lop"],
            sv["diem_tb"]
        ))

    print("=========================================")


def cap_nhat_sinh_vien(danh_sach, ma_sv):
    """
    Cập nhật thông tin của một sinh viên.

    Args:
        danh_sach (list): Danh sách sinh viên.
        ma_sv (str): Mã sinh viên cần cập nhật.

    Returns:
        bool: True nếu cập nhật thành công, False nếu thất bại.
    """
    for sv in danh_sach:
        if sv["ma_sv"] == ma_sv:
            ho_ten = input("Nhập họ tên mới: ").strip()
            lop = input("Nhập lớp mới: ").strip()

            try:
                diem_tb = float(input("Nhập điểm trung bình mới: "))
            except ValueError:
                print("Điểm phải là số!")
                return False

            if not ho_ten or not lop:
                print("Thông tin không được để trống!")
                return False

            if not 0 <= diem_tb <= 10:
                print("Điểm phải từ 0 đến 10!")
                return False

            sv["ho_ten"] = ho_ten
            sv["lop"] = lop
            sv["diem_tb"] = diem_tb

            print("Cập nhật sinh viên thành công!")
            return True

    print("Không tìm thấy sinh viên!")
    return False


def xoa_sinh_vien(danh_sach, ma_sv):
    """
    Xóa sinh viên khỏi danh sách theo mã sinh viên.

    Args:
        danh_sach (list): Danh sách sinh viên.
        ma_sv (str): Mã sinh viên cần xóa.

    Returns:
        bool: True nếu xóa thành công, False nếu thất bại.
    """
    for sv in danh_sach:
        if sv["ma_sv"] == ma_sv:
            danh_sach.remove(sv)
            print("Xóa sinh viên thành công!")
            return True

    print("Không tìm thấy sinh viên!")
    return False
