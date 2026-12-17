"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    hang_doi = LinkedQueue()

    hang_doi.enqueue("DG01")
    hang_doi.enqueue("DG02")
    hang_doi.enqueue("DG03")

    assert hang_doi.roi_hang("DG03") == True

    hang_doi.enqueue("DG04")

    assert hang_doi.dequeue() == "DG01"
    assert hang_doi.dequeue() == "DG02"
    assert hang_doi.dequeue() == "DG04"


def test_roi_don_giat_dau_hang():
    hang_doi = LinkedQueue()

    hang_doi.enqueue("DG01")
    hang_doi.enqueue("DG02")

    assert hang_doi.roi_hang("DG01") == True

    assert hang_doi.dequeue() == "DG02"
