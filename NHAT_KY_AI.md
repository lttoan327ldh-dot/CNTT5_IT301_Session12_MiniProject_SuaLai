# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Claude | <<DÁN LINK CHIA SẺ CUỘC TRÒ CHUYỆN>> | tram_sac.py, tien_sac.py, do_hieu_nang.py, main.py, bo_phien_xong |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[]` trả 0; hai phiên 32 và 10 kWh trả 42 | Đúng yêu cầu, duyệt một lần |
| ai_bo_phien_xong | Loại bỏ, thay bằng bo_phien_xong | Đầu vào 3 phiên A xong, B xong, C dang: AI trả B và C (B vẫn là "xong") và ds_phien bị sửa thành B, C; bo_phien_xong trả C và ds_phien còn nguyên 3 phiên | Vừa sai kết quả vừa sửa đầu vào |
| ai_dem_luot | Giữ (ghi chú: chậm khi nhiều phiên) | `["A","B","A"]` trả `[("A",2),("B",1)]`; `[]` trả `[]`; `["B","A","B","A","C"]` trả `[("B",2),("A",2),("C",1)]` đúng thứ tự xuất hiện đầu | Kết quả đúng và đúng thứ tự; chỉ chậm vì O(n²). Bản O(n) cần dict, mà C-03 cấm dict/set để tra cứu, nên giữ nguyên, ghi rõ giới hạn |

## 3. Các trường hợp biên đã dùng để kiểm chứng mã Phần 2

Mình không ghi nhận chỗ nào AI viết sai ở Phần 2, nên liệt kê các trường hợp biên đã tự chạy để kiểm chứng (kết quả đều đúng như đề):

| Trường hợp | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|
| `xe_den` pin 19 và pin 20 | 19 vào hàng ưu tiên, 20 vào hàng thường | đúng |
| `xe_den` pin 0 (có khoảng trắng " 0 ") | hàng ưu tiên | đúng |
| pin `"abc"`, `""`, `"101"`, `"-1"`, `"1.5"` | `ValueError("Pin phải là số nguyên từ 0 đến 100")` | đúng |
| biển số sai định dạng | `ValueError("Biển số không hợp lệ")` (kiểm tra trước pin) | đúng |
| xe đã có ở một trong hai hàng | `ValueError("Xe đã có trong hàng chờ")` | đúng |
| `goi_xe` khi hai hàng rỗng | `None` | đúng |
| 5 xe ưu tiên U1–U5 và 2 xe thường T1, T2 | thứ tự gọi U1, U2, U3, T1, U4, U5, T2 | đúng |
| `tien_sac` với 0, 10, 11, 30, 31, 35 kWh | 0; 35.000; 39.000; 115.000; 119.500; 137.500 | đúng |
| `tien_sac` với bảng giá khác `[(2,1),(3,10),(None,100)]`, 7 kWh | 2·1 + 3·10 + 2·100 = 232 | đúng |
| menu: chữ, để trống, số âm, kWh 0 / 201 / "abc", biển số sai, hoàn tác khi chưa có thao tác | in thông báo lỗi đúng chữ, chương trình không dừng | đúng |

Chuỗi thao tác menu đầy đủ chạy đến khi chọn 0 không phát sinh Traceback, và `python -m pytest -q` trong `voltgo_station` cho kết quả tất cả test xanh.
