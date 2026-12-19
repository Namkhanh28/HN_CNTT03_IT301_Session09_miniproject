# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Nguyễn Danh Nam Khánh
- **Lớp:** (Điền tên lớp của bạn)
- **Link repository:** (Điền link GitHub repository `[Tên Lớp]_IT301_MiniProject01`)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Linux 4.19.0-gvisor x86_64, Python 3.10.16

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng  | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
| ---------- | ---------------- | ----------------------- | ---------- | --------------------------- |
| Hàng xe chờ (FR-01, FR-05)               | `LinkedQueue` (danh sách liên kết đơn có `head` và `tail`) | `enqueue`: $O(1)$, `dequeue`: $O(1)$, `size`: $O(1)$ | Đảm bảo đúng nguyên tắc FIFO (xe đến trước vào sạc trước) và không phải dịch chuyển phần tử khi lấy xe ở đầu hàng. | Python `list` dùng `pop(0)` bị loại vì mỗi lần lấy đầu hàng tốn $O(n)$ do dịch mảng. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_uu_tien_lien_tiep` | Kiểm tra rỗng, tăng/đặt lại đếm và `dequeue`: $O(1)$ | Tách rõ hai luồng xe (pin < 20% và pin >= 20%) và tránh tình trạng xe thường bị chờ vô hạn (starvation) nhờ tỉ lệ 2:1. | Một hàng đợi duy nhất phải chèn giữa hoặc duyệt tìm xe ưu tiên tốn $O(n)$. |
| Xe rời hàng chờ (FR-07)                  | `LinkedQueue.roi_hang(value)` duyệt bằng hai con trỏ `prev`, `current` | Duyệt tìm và ngắt nối node: $O(n)$ | Giữ nguyên thứ tự các xe còn lại trong hàng mà chỉ cần cập nhật con trỏ, không dịch mảng. | `list.remove(x)` tuy cũng $O(n)$ nhưng làm `dequeue` bằng `pop(0)` chậm theo. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03)    | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear`: $O(1)$, `dat_lich` (kiểm tra trùng): $O(n)$, `huy_lich`: $O(n)$ | Hai ngăn xếp LIFO mô hình hoá tự nhiên lịch sử thao tác gần nhất; lưu kèm `vi_tri` khi huỷ để khôi phục đúng thứ tự ban đầu. | Chỉ dùng một danh sách lưu snapshot toàn bộ lịch sạc sẽ tốn bộ nhớ $O(k \cdot n)$ cho mỗi thao tác. |
| Danh sách 5 xe vừa gọi (FR-06)           | `list` (`vua_goi`) giới hạn tối đa 5 phần tử | `append` và `pop(0)` trên kích thước cố định $\le 5$: $O(1)$ | Kích thước cố định rất nhỏ (5 phần tử) nên chi phí không đổi, dễ nối chuỗi hiển thị theo thứ tự. | Dùng `LinkedQueue` riêng cho 5 phần tử không mang lại lợi ích hiệu năng đáng kể mà tăng độ phức tạp mã. |
| Tính tiền theo bậc (FR-08)               | `list` các tuple `(gioi_han, don_gia)` + hàm đệ quy `tien_sac` | Đệ quy trên $k$ bậc giá: $O(k)$ (với $k=3$ thực tế là $O(1)$) | Đáp ứng yêu cầu không dùng vòng lặp, dễ mở rộng/thay đổi biểu giá bằng cách chỉnh `BANG_GIA`. | Viết cứng chuỗi `if/elif` cho từng bậc khó bảo trì khi thay đổi số lượng bậc giá. |

## 2. Độ phức tạp các phương thức

| Phương thức                     | Big-O (xấu nhất) | Lý do (một câu) |
| ------------------------------- | ---------------- | --------------- |
| LinkedQueue.enqueue             | $O(1)$           | Chỉ tạo một `Node` mới và cập nhật trực tiếp con trỏ `tail` (và `head` nếu rỗng). |
| LinkedQueue.dequeue             | $O(1)$           | Chỉ đọc `head.value` và dịch con trỏ `head` sang `head.next` (đặt `tail = None` nếu rỗng). |
| LinkedQueue.roi_hang            | $O(n)$           | Trường hợp xấu nhất xe cần rời nằm ở cuối hàng hoặc không tồn tại nên phải duyệt toàn bộ $n$ node. |
| LichSac.huy_lich                | $O(n)$           | Phải kiểm tra sự tồn tại, tìm chỉ số `index()` và xoá phần tử `pop(vi_tri)` trên `list` tối đa $n$ phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$           | Pop/push stack chỉ mất $O(1)$ nhưng `ds_lich.insert(vi_tri, bien_so)` phải dịch các phần tử phía sau. |
| TramSac.xe_den                  | $O(1)$           | Chuẩn hoá chuỗi biển số, kiểm tra ngưỡng pin và gọi `LinkedQueue.enqueue` đều có chi phí không đổi. |
| TramSac.goi_xe                  | $O(1)$           | Chỉ kiểm tra hai hàng rỗng, gọi `LinkedQueue.dequeue` và cập nhật danh sách cố định tối đa 5 xe vừa gọi. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
       n | list.pop(0) (ms) | LinkedQueue (ms) |   deque (ms)
--------------------------------------------------------------
    5000 |              2.9 |              3.4 |          0.5
   10000 |             11.0 |              6.5 |          1.1
   20000 |             42.8 |             18.1 |          2.6
   40000 |            176.5 |             21.1 |          4.8
```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi $n$ tăng gấp đôi (từ 5.000 lên 10.000, 20.000 và 40.000), thời gian của `list.pop(0)` tăng khoảng **4 lần** (từ 2,9 ms lên 11,0 ms, 42,8 ms và 176,5 ms) vì mỗi lần xoá phần tử đầu phải dịch chuyển toàn bộ các phần tử còn lại nên tổng độ phức tạp là $O(n^2)$. Trong khi đó, `LinkedQueue.dequeue` và `collections.deque.popleft()` chỉ tăng xấp xỉ **2 lần** (riêng `LinkedQueue` từ 20.000 lên 40.000 bị dao động nhẹ do cơ chế cấp phát/thu gom bộ nhớ) vì mỗi thao tác lấy đầu hàng đều là $O(1)$ nên tổng cho $n$ lần là $O(n)$. `collections.deque` nhanh hơn `LinkedQueue` khoảng 4–7 lần do được cài đặt bằng C tối ưu sẵn trong thư viện chuẩn của Python. Kết luận: với bài tập học thuật cần tự cài đặt thì dùng `LinkedQueue` là phù hợp; còn trong sản phẩm thực tế VoltGo nên dùng `collections.deque` để đạt hiệu năng cao nhất.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm              | Đúng/Sai với yêu cầu | Big-O | Giải thích |
| ---------------- | -------------------- | ----- | ---------- |
| ai_tong_kwh      | Đúng                 | $O(n)$ | Duyệt qua tất cả $n$ phiên sạc một lần và cộng dồn `phien["kwh"]`; trả về 0 khi danh sách rỗng. |
| ai_bo_phien_xong | Sai                  | $O(n^2)$ | Vừa lặp `for phien in ds_phien` vừa gọi `ds_phien.remove(phien)` làm thay đổi danh sách gốc (vi phạm yêu cầu) và bỏ sót phần tử khi hai phiên `"xong"` đứng liền nhau do chỉ số bị dịch; ngoài ra `remove` tốn $O(n)$ trong vòng lặp nên tổng là $O(n^2)$. |
| ai_dem_luot      | Đúng                 | $O(n^2)$ | Kết quả đúng thứ tự xuất hiện đầu tiên nhưng không tối ưu: mỗi vòng lặp lại tạo list tạm `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` (đều $O(n)$); có thể tối ưu về $O(n)$ bằng `dict`. |
