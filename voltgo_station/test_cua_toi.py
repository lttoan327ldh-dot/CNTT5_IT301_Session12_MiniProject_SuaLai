# test_cua_toi.py - FR-04 (AI-0, KHÔNG dùng AI)
# Test cho FR-01..FR-03. Dùng assert; kiểm tra ngoại lệ bằng try/except (không dùng pytest.raises).
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def bao_loi(ham, kieu_loi, thong_bao):
    """Gọi ham(); đúng khi nó báo kieu_loi với đúng thong_bao. Không báo lỗi hoặc sai lỗi -> False."""
    try:
        ham()
    except kieu_loi as loi:
        return str(loi) == thong_bao
    except Exception:
        return False
    return False


# ---------- FR-01: LinkedQueue ----------
def test_queue_rong():
    q = LinkedQueue()
    assert q.size() == 0 and q.is_empty()
    assert q.head is None and q.tail is None
    assert bao_loi(q.dequeue, IndexError, "hàng đợi rỗng")


def test_queue_mot_phan_tu_lay_ra_thi_head_tail_none():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.head is q.tail and q.size() == 1
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_lay_het_roi_them_lai():
    q = LinkedQueue()
    for x in [1, 2, 3]:
        q.enqueue(x)
    for _ in range(3):
        q.dequeue()
    assert bao_loi(q.dequeue, IndexError, "hàng đợi rỗng")
    q.enqueue(9)                      # tail phải được dựng lại đúng sau khi hàng rỗng
    q.enqueue(10)
    assert q.to_list() == [9, 10] and q.size() == 2
    assert q.head.value == 9 and q.tail.value == 10


def test_queue_thu_tu_vao_truoc_ra_truoc():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.peek() == "A"
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == ["A", "B", "C"]


def test_queue_roi_hang_o_dau():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"] and q.head.value == "B" and q.tail.value == "C"
    assert q.size() == 2


def test_queue_roi_hang_o_giua():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("B") is True
    assert q.to_list() == ["A", "C"] and q.size() == 2
    assert q.head.value == "A" and q.tail.value == "C"


def test_queue_roi_hang_o_cuoi_thi_tail_lui_lai():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("C") is True
    assert q.tail.value == "B" and q.tail.next is None and q.size() == 2
    q.enqueue("D")                    # nếu tail sai thì D sẽ bị mất
    assert q.to_list() == ["A", "B", "D"]


def test_queue_roi_hang_phan_tu_duy_nhat_va_khong_co():
    q = LinkedQueue()
    assert q.roi_hang("X") is False   # hàng rỗng
    q.enqueue("A")
    assert q.roi_hang("X") is False and q.size() == 1   # không có: giữ nguyên
    assert q.roi_hang("A") is True
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("B")
    assert q.to_list() == ["B"]


def test_queue_roi_hang_chi_bo_node_dau_tien_trung_gia_tri():
    q = LinkedQueue()
    for x in ["A", "B", "A"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A"] and q.size() == 2


# ---------- FR-02: LinkedStack ----------
def test_stack_rong():
    s = LinkedStack()
    assert s.is_empty() and s.size() == 0
    assert bao_loi(s.pop, IndexError, "ngăn xếp rỗng")
    assert bao_loi(s.peek, IndexError, "ngăn xếp rỗng")


def test_stack_vao_sau_ra_truoc_va_peek_khong_lay_ra():
    s = LinkedStack()
    for x in [1, 2, 3]:
        s.push(x)
    assert s.peek() == 3 and s.size() == 3
    assert [s.pop(), s.pop(), s.pop()] == [3, 2, 1]
    assert s.is_empty()


def test_stack_clear_roi_dung_lai():
    s = LinkedStack()
    s.push("a")
    s.push("b")
    s.clear()
    assert s.size() == 0 and s.is_empty()
    assert bao_loi(s.pop, IndexError, "ngăn xếp rỗng")
    s.clear()                         # clear trên ngăn xếp rỗng vẫn ổn
    s.push("c")
    assert s.peek() == "c" and s.size() == 1


# ---------- FR-03: LichSac ----------
def test_lich_dat_trung_bao_loi_va_khong_ghi_gi():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    assert bao_loi(lambda: lich.dat_lich("51K-111.11"), ValueError, "Xe đã có lịch sạc")
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"      # chỉ có 1 thao tác trong lịch sử
    assert lich.hoan_tac() is None


def test_lich_huy_khong_co_tra_false():
    lich = LichSac()
    assert lich.huy_lich("51K-111.11") is False
    assert lich.hoan_tac() is None


def test_lich_hoan_tac_huy_chen_lai_dung_vi_tri():
    lich = LichSac()
    for bs in ["A", "B", "C"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True            # huỷ ở giữa
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]


def test_lich_hoan_tac_nhieu_buoc_ve_rong_roi_lam_lai_het():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.huy_lich("A")
    assert lich.hoan_tac() == "A" and lich.hoan_tac() == "B" and lich.hoan_tac() == "A"
    assert lich.ds_lich == [] and lich.hoan_tac() is None
    assert lich.lam_lai() == "A" and lich.ds_lich == ["A"]
    assert lich.lam_lai() == "B" and lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "A" and lich.ds_lich == ["B"]     # làm lại thao tác huỷ
    assert lich.lam_lai() is None


def test_lich_thao_tac_moi_sau_hoan_tac_mat_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.dat_lich("B")                           # thao tác mới thành công
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_lich_thao_tac_that_bai_khong_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    assert lich.huy_lich("Z") is False           # thất bại -> không phải thao tác mới
    assert bao_loi(lambda: lich.dat_lich("A") or lich.dat_lich("A"), ValueError, "Xe đã có lịch sạc")
    # dat_lich("A") đầu tiên thành công (xoá lam_lai), lần hai báo lỗi; kiểm tra lịch còn đúng
    assert lich.ds_lich == ["A"]


def test_lich_lam_lai_khi_chua_hoan_tac_tra_none():
    lich = LichSac()
    assert lich.lam_lai() is None
    lich.dat_lich("A")
    assert lich.lam_lai() is None and lich.ds_lich == ["A"]


def test_stack_size_giam_sau_pop():
    s = LinkedStack()
    for x in [1, 2, 3]:
        s.push(x)
    s.pop()
    assert s.size() == 2
    s.pop()
    s.pop()
    assert s.size() == 0 and s.is_empty()


def test_lich_huy_thanh_cong_cung_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.hoan_tac()                              # B chờ làm lại
    assert lich.huy_lich("A") is True            # thao tác mới thành công
    assert lich.lam_lai() is None
    assert lich.ds_lich == []


def test_lich_lam_lai_xong_van_hoan_tac_duoc_nua():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.lam_lai()
    assert lich.ds_lich == ["A"]
    assert lich.hoan_tac() == "A"                # lam_lai phải ghi lại vào _lich_su
    assert lich.ds_lich == []
