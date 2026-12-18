"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    if kwh <= 0 or not bang_gia:               # hết điện cần tính, hoặc hết bậc -> dừng
        return 0
    so_kwh, don_gia = bang_gia[0]
    if so_kwh is None or kwh <= so_kwh:        # bậc cuối (None) hoặc bậc này đủ chứa phần còn lại
        return kwh * don_gia
    return so_kwh * don_gia + tien_sac(kwh - so_kwh, bang_gia[1:])   # đủ 1 bậc + đệ quy phần còn lại


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
