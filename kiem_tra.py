
import unittest
from unittest.mock import patch

from quan_ly_du_lieu import them_sinh_vien, tim_sinh_vien
from xu_ly_sinh_vien import (
    hien_thi_danh_sach,
    cap_nhat_sinh_vien,
    xoa_sinh_vien
)


class TestQuanLySinhVien(unittest.TestCase):
    """Kiểm thử các chức năng quản lý sinh viên."""

    def setUp(self):
        """Tạo danh sách sinh viên mẫu trước mỗi ca kiểm thử."""
        self.danh_sach = [
            {
                "ma_sv": "SV01",
                "ho_ten": "Nguyen Van An",
                "lop": "CNTT1",
                "diem_tb": 8.5
            }
        ]

    # Kiểm thử chức năng thêm sinh viên

    @patch("builtins.input", side_effect=[
        "SV02", "Tran Thi Binh", "CNTT2", "9.0"
    ])
    def test_them_sinh_vien_thanh_cong(self, mock_input):
        them_sinh_vien(self.danh_sach)
        self.assertEqual(len(self.danh_sach), 2)

    @patch("builtins.input", side_effect=["SV01"])
    def test_them_sinh_vien_trung_ma(self, mock_input):
        them_sinh_vien(self.danh_sach)
        self.assertEqual(len(self.danh_sach), 1)

    @patch("builtins.input", side_effect=[
        "SV03", "Le Van C", "CNTT3", "11"
    ])
    def test_them_sinh_vien_diem_khong_hop_le(self, mock_input):
        them_sinh_vien(self.danh_sach)
        self.assertEqual(len(self.danh_sach), 1)

    # Kiểm thử chức năng tìm kiếm

    def test_tim_sinh_vien_tim_thay(self):
        ket_qua = tim_sinh_vien(self.danh_sach, "SV01")
        self.assertIsNotNone(ket_qua)
        self.assertEqual(ket_qua["ho_ten"], "Nguyen Van An")

    def test_tim_sinh_vien_khong_tim_thay(self):
        ket_qua = tim_sinh_vien(self.danh_sach, "SV99")
        self.assertIsNone(ket_qua)

    # Kiểm thử chức năng hiển thị

    def test_hien_thi_danh_sach_co_du_lieu(self):
        with patch("builtins.print") as mock_print:
            hien_thi_danh_sach(self.danh_sach)
            self.assertTrue(mock_print.called)

    def test_hien_thi_danh_sach_rong(self):
        with patch("builtins.print") as mock_print:
            hien_thi_danh_sach([])
            mock_print.assert_called_with(
                "Danh sách sinh viên đang trống!"
            )

    # Kiểm thử chức năng cập nhật

    @patch("builtins.input", side_effect=[
        "Nguyen Van B", "CNTT2", "9.0"
    ])
    def test_cap_nhat_sinh_vien_thanh_cong(self, mock_input):
        ket_qua = cap_nhat_sinh_vien(self.danh_sach, "SV01")
        self.assertTrue(ket_qua)
        self.assertEqual(
            self.danh_sach[0]["ho_ten"], "Nguyen Van B"
        )

    def test_cap_nhat_sinh_vien_khong_tim_thay(self):
        ket_qua = cap_nhat_sinh_vien(self.danh_sach, "SV99")
        self.assertFalse(ket_qua)

    @patch("builtins.input", side_effect=[
        "Nguyen Van B", "CNTT2", "11"
    ])
    def test_cap_nhat_diem_khong_hop_le(self, mock_input):
        ket_qua = cap_nhat_sinh_vien(self.danh_sach, "SV01")
        self.assertFalse(ket_qua)

    # Kiểm thử chức năng xóa

    def test_xoa_sinh_vien_thanh_cong(self):
        ket_qua = xoa_sinh_vien(self.danh_sach, "SV01")
        self.assertTrue(ket_qua)
        self.assertEqual(len(self.danh_sach), 0)

    def test_xoa_sinh_vien_khong_tim_thay(self):
        ket_qua = xoa_sinh_vien(self.danh_sach, "SV99")
        self.assertFalse(ket_qua)
        self.assertEqual(len(self.danh_sach), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
