"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")
    q.enqueue("DG-333")

    # Đơn giặt cuối rời hàng.
    assert q.roi_hang("DG-333") is True
    assert q.to_list() == ["DG-111", "DG-222"]
    assert q.size() == 2
    assert q.tail.value == "DG-222"          # tail phải lùi về node đứng trước

    # Thêm đơn giặt mới: phải nối đúng sau DG-222 (bắt lỗi quên cập nhật tail).
    q.enqueue("DG-444")
    assert q.to_list() == ["DG-111", "DG-222", "DG-444"]
    assert q.size() == 3
    assert q.head.value == "DG-111"
    assert q.tail.value == "DG-444"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")

    # Đơn giặt đầu rời hàng.
    assert q.roi_hang("DG-111") is True
    assert q.size() == 1
    assert q.head.value == "DG-222"          # head phải dịch sang node kế tiếp

    # Đơn giặt được dequeue() tiếp theo phải là DG-222 (bắt lỗi quên cập nhật head).
    assert q.dequeue() == "DG-222"
    assert q.is_empty()
    assert q.size() == 0
    assert q.tail is None