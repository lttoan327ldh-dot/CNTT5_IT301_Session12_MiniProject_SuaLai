# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Lê Tấn Toàn
- **Lớp:** CNTT5 – IT301A-KS25
- **Link repository:** https://github.com/lttoan327ldh-dot/CNTT5_IT301_Session12_Miniproject

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai LinkedQueue (ưu tiên, thường) | enqueue, dequeue: O(1) | Xe đến sau xếp cuối, gọi từ đầu (vào trước ra trước); có tail nên thêm cuối không phải duyệt | list: pop(0) là O(n); deque: đề cấm (C-02) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai hàng riêng + biến đếm số xe ưu tiên liên tiếp | goi_xe: O(1) | Chỉ cần xem hàng nào rỗng và biến đếm; không phải tìm kiếm | Một hàng duy nhất sắp theo ưu tiên: chèn là O(n) và xe thường bị bỏ quên |
| Xe rời hàng chờ (FR-07) | LinkedQueue.roi_hang | O(n) | Phải tìm xe rồi sửa liên kết của node đứng trước | Đánh dấu "đã rời" mà không xoá: hàng phình ra, size sai |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list ds_lich + hai LinkedStack | push, pop: O(1); huy_lich: O(n) | Thao tác gần nhất phải được hoàn tác trước (vào sau ra trước) | Lưu bản sao cả lịch sau mỗi thao tác: tốn O(n) bộ nhớ mỗi lần; dùng hàng đợi: sai thứ tự |
| Danh sách 5 xe vừa gọi (FR-06) | deque(maxlen=5) | append: O(1) | Tự bỏ xe cũ nhất khi đầy | list + pop(0): O(n) |
| Tính tiền theo bậc (FR-08) | Đệ quy trên bảng giá (list các cặp) | O(số bậc) | Mỗi bước xử lý một bậc rồi gọi lại với phần còn lại | Vòng lặp: đề cấm |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối thẳng sau tail, không duyệt |
| LinkedQueue.dequeue | O(1) | Chỉ dịch head một bước |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt hết hàng để tìm giá trị |
| LinkedQueue.size / LinkedStack.size | O(1) | Chỉ đọc biến _size đã được cập nhật mỗi lần thêm/bớt |
| LinkedStack.push, pop, peek, clear | O(1) | Chỉ thao tác ở đỉnh (head); clear chỉ đặt head = None và _size = 0 |
| LichSac.dat_lich | O(n) | Kiểm tra trùng bằng `in` trên list ds_lich (duyệt tối đa n biển số) |
| LichSac.huy_lich | O(n) | Tìm vị trí biển số trong list và xoá đi |
| LichSac.hoan_tac | O(n) | Hoàn tác "huỷ" chèn lại vào giữa list (dịch các phần tử sau); hoàn tác "đặt" phải tìm biển số để bỏ |
| TramSac.xe_den | O(n) | Kiểm tra xe đã có trong hàng chờ bằng cách duyệt cả hai hàng |
| LichSac.lam_lai | O(n) | Làm lại "huỷ" là pop(vị trí) trên list nên phải dịch phần tử |
| TramSac.roi_hang | O(n) | Gọi LinkedQueue.roi_hang ở tối đa hai hàng, mỗi hàng duyệt tối đa n node |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, dequeue và cập nhật biến đếm |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
<<CHẠY python main.py, CHỌN 10, DÁN BẢNG IN RA VÀO ĐÂY>>
```

Nhận xét: Khi n tăng gấp đôi, thời gian của `list.pop(0)` tăng khoảng 4 lần (n² nên gấp đôi n thì gấp bốn), còn `LinkedQueue` và `deque` chỉ tăng khoảng 2 lần (tổng n lần thao tác O(1)). `list.pop(0)` chậm vì mỗi lần lấy đầu phải dịch toàn bộ phần tử còn lại sang trái, O(n) mỗi lần, nên lấy hết n phần tử tốn O(n²). `dequeue` của LinkedQueue chỉ dời `head` một bước nên O(1). `deque` nhanh nhất vì cài đặt bằng C, nhưng cùng bậc O(1) với LinkedQueue; LinkedQueue chậm hơn một hằng số do mỗi thao tác là mã Python. Với VoltGo, đề bắt buộc LinkedQueue (C-02); nếu không bị ràng buộc thì chọn `deque`, và không bao giờ dùng `list.pop(0)` cho hàng chờ lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt mỗi phiên một lần và cộng dồn kwh |
| ai_bo_phien_xong | Sai | O(n²) | Xoá phần tử trong lúc duyệt chính danh sách đó nên bỏ sót phiên "xong" đứng liền nhau; còn sửa trực tiếp ds_phien rồi trả về chính nó, trái yêu cầu "không làm thay đổi ds_phien" |
| ai_dem_luot | Đúng kết quả | O(n²) | Mỗi biển số dựng lại list cặp (O(n)) và gọi count (O(n)); chạy đúng nhưng chậm khi nhiều phiên |

### Bản sửa `bo_phien_xong`

`return [p for p in ds_phien if p["trang_thai"] != "xong"]`: tạo list mới nên không sửa `ds_phien`, giữ thứ tự, duyệt một lần nên O(n). Kiểm chứng: đầu vào 3 phiên (A xong, B xong, C đang sạc) trả đúng `[C]` và `ds_phien` vẫn còn 3 phiên.

### Vì sao `ai_dem_luot` chậm hơn mức cần thiết

Mỗi biển số mới, hàm dựng lại list các biển số đã đếm `[cap[0] for cap in ket_qua]` (O(k)) rồi gọi `count` (O(n)); tổng O(n²) trong trường hợp xấu. Cách nhanh hơn là đếm bằng dict (O(n)) nhưng ràng buộc C-03 cấm dict/set làm công cụ tra cứu, nên hàm này chỉ chấp nhận được khi số lượt sạc trong ngày nhỏ.
