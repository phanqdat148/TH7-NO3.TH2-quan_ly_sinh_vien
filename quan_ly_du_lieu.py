def them_sinh_vien(danh_sach):
    """
    Thêm một sinh viên mới vào danh sách.

    Args:
        danh_sach (list): Danh sách sinh viên.

    Returns:
        list: Danh sách sinh viên sau khi thêm.
    """
    ma_sv = input("Nhập mã sinh viên: ").strip()

    # Kiểm tra mã sinh viên đã tồn tại
    if tim_sinh_vien(danh_sach, ma_sv) is not None:
        print("Mã sinh viên đã tồn tại!")
        return danh_sach

    ho_ten = input("Nhập họ tên: ").strip()
    lop = input("Nhập lớp: ").strip()

    try:
        diem_tb = float(input("Nhập điểm trung bình: "))
        if not 0 <= diem_tb <= 10:
            print("Điểm phải nằm trong khoảng 0 đến 10!")
            return danh_sach
    except ValueError:
        print("Điểm phải là một số!")
        return danh_sach

    if not ma_sv or not ho_ten or not lop:
        print("Thông tin không được để trống!")
        return danh_sach

    sinh_vien = {
        "ma_sv": ma_sv,
        "ho_ten": ho_ten,
        "lop": lop,
        "diem_tb": diem_tb
    }

    danh_sach.append(sinh_vien)
    print("Thêm sinh viên thành công!")

    return danh_sach


def tim_sinh_vien(danh_sach, ma_sv):
    """
    Tìm sinh viên theo mã sinh viên.

    Args:
        danh_sach (list): Danh sách sinh viên.
        ma_sv (str): Mã sinh viên cần tìm.

    Returns:
        dict | None: Thông tin sinh viên hoặc None nếu không tìm thấy.
    """
    for sinh_vien in danh_sach:
        if sinh_vien["ma_sv"] == ma_sv:
            return sinh_vien

    return None
