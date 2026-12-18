"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def doc_kwh():
    """Đọc số kWh nguyên 1-200, sai thì báo đúng thông báo của đề."""
    thong_bao = "Số kWh phải là số nguyên từ 1 đến 200"
    try:
        kwh = int(input("Số kWh: ").strip())
    except ValueError:
        raise ValueError(thong_bao)
    if not 1 <= kwh <= 200:
        raise ValueError(thong_bao)
    return kwh


def xu_ly(chon, tram, lich):
    """Làm một chức năng. ValueError (nếu có) nổi lên cho main() in thành "Lỗi: ..."."""
    if chon == "1":
        bs = input("Biển số: ")
        pin = input("Phần trăm pin: ")
        loai, bien_so = tram.xe_den(bs, pin)
        print(f"Đã xếp {bien_so} vào hàng {'ưu tiên' if loai == 'uu_tien' else 'thường'}.")
    elif chon == "2":
        xe = tram.goi_xe()
        print(f"Mời xe {xe} vào trụ sạc." if xe else "Không có xe đang chờ.")
    elif chon == "3":
        bs = chuan_hoa_bien_so(input("Biển số: "))
        if tram.roi_hang(bs):
            print(f"Xe {bs} đã rời hàng chờ.")
        else:
            print("Lỗi: Không tìm thấy xe trong hàng chờ")
    elif chon == "4":
        so_ut, so_th = tram.so_xe_cho()
        print(f"Ưu tiên ({so_ut}): {noi(tram.hang_uu_tien.to_list())}")
        print(f"Thường ({so_th}): {noi(tram.hang_thuong.to_list())}")
        print(f"Vừa gọi: {noi(list(tram.gan_day))}")
    elif chon == "5":
        bs = chuan_hoa_bien_so(input("Biển số: "))
        lich.dat_lich(bs)
        print(f"Đã đặt lịch cho {bs}.")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")
    elif chon == "6":
        bs = chuan_hoa_bien_so(input("Biển số: "))
        if lich.huy_lich(bs):
            print(f"Đã huỷ lịch của {bs}.")
        else:
            print("Lỗi: Không có lịch của xe này")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")
    elif chon == "7":
        bs = lich.hoan_tac()
        print(f"Đã hoàn tác thao tác của {bs}." if bs else "Không có thao tác để hoàn tác.")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")
    elif chon == "8":
        bs = lich.lam_lai()
        print(f"Đã làm lại thao tác của {bs}." if bs else "Không có thao tác để làm lại.")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")
    elif chon == "9":
        kwh = doc_kwh()
        print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")   # dinh_dang_tien đã có sẵn "đ"
    elif chon == "10":
        print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
        for dong in do_goi_het([20000, 40000, 80000]):
            print(" | ".join(str(x) for x in dong))
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram, lich = TramSac(), LichSac()
    print(MENU)
    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
            if chon == "0":
                print("Tạm biệt!")
                break
            xu_ly(chon, tram, lich)
        except ValueError as loi:                 # mọi lỗi nghiệp vụ -> in "Lỗi: ..." rồi chạy tiếp
            print(f"Lỗi: {loi}")
        except EOFError:                          # hết dữ liệu nhập thì thoát cho khỏi treo
            break
        print()


if __name__ == "__main__":
    main()
