# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / lỗi |
|---|---|---|---|
| 1. Xem ưu tiên | Danh sách chờ gồm các tuple `(mã, tên, hạng, điểm, giờ)` | In danh sách mới theo thứ tự ưu tiên; danh sách đăng ký gốc không đổi | Danh sách rỗng thì không có dòng hành khách |
| 2. Thêm hành khách | Mã, tên, hạng, điểm, giờ dưới dạng chuỗi | Thêm tuple đã chuẩn hóa vào cuối danh sách; trả mã in hoa | Kiểm tra lần lượt mã `VN` + 4 chữ số; trùng mã; tên rỗng; hạng hợp lệ; điểm là số nguyên 0–10.000.000; giờ hợp lệ. Mỗi lỗi phát sinh `ValueError` đúng thông báo đề bài |
| 3. Cấp ghế | Số ghế trống `k` | Trả về `k` người đầu danh sách ưu tiên và xóa họ khỏi danh sách chờ; người còn lại giữ thứ tự đăng ký | Danh sách rỗng: `Danh sách chờ đang trống`. `k` không phải số nguyên hoặc ngoài 1..n: `Số ghế phải từ 1 đến <n>` |
| 4. Thoát | Lựa chọn `4` | In `Tạm biệt!` và kết thúc vòng lặp | Lựa chọn khác 1–4 in thông báo lựa chọn không hợp lệ, sau đó hiện lại menu |

## 2. Luồng chương trình

1. Tạo danh sách chờ ban đầu bằng `make_waitlist()`.
2. Hiện menu và đọc lựa chọn.
3. Với lựa chọn 1, gọi `priority_list()` rồi in kết quả.
4. Với lựa chọn 2, lần lượt đọc 5 trường, gọi `add_passenger()`. Nếu có `ValueError`, in `Lỗi: ...`; tiếp tục vòng lặp.
5. Với lựa chọn 3, đọc số ghế, gọi `upgrade()`, in người được nâng hạng và số người còn chờ. Nếu có `ValueError`, in `Lỗi: ...`; tiếp tục vòng lặp.
6. Với lựa chọn 4, in lời chào tạm biệt và dừng. Lựa chọn khác thì báo sai và lặp lại.

Các hàm nghiệp vụ trong `nang_hang.py` chỉ xử lý dữ liệu, không gọi `input()` hoặc `print()`.

## 3. Khóa tuple, chạy tay

Khóa dùng trong đúng một lần `sorted()`:

```python
(TIER_RANK[row[2]], -row[3], row[4], row[0])
```

Python so tuple từ trái sang phải:
1. `TIER_RANK`: số nhỏ hơn là hạng ưu tiên cao hơn.
2. `-điểm`: điểm càng lớn thì số âm càng nhỏ, nên được xếp trước.
3. `giờ`: chuỗi `HH:MM` có dạng cố định nên thứ tự từ điển cũng là thứ tự thời gian tăng dần.
4. `mã`: nếu ba tiêu chí trước bằng nhau, mã tăng dần quyết định thứ tự.

| Hành khách | Hạng | Điểm | Giờ | Khóa |
|---|---:|---:|---|---|
| VN1001 An | Bạc | 52.000 | 06:40 | `(3, -52000, '06:40', 'VN1001')` |
| VN1002 Bình | Vàng | 88.000 | 06:55 | `(1, -88000, '06:55', 'VN1002')` |
| VN1003 Chi | Bạch kim | 150.000 | 07:20 | `(0, -150000, '07:20', 'VN1003')` |
| VN1004 Dũng | Vàng | 88.000 | 06:30 | `(1, -88000, '06:30', 'VN1004')` |
| VN1005 Giang | Titan | 61.000 | 06:10 | `(2, -61000, '06:10', 'VN1005')` |
| VN1006 Hà | Thường | 0 | 06:05 | `(4, 0, '06:05', 'VN1006')` |
| VN1007 Khánh | Vàng | 120.000 | 07:05 | `(1, -120000, '07:05', 'VN1007')` |

Thứ tự sau khi xếp: **VN1003, VN1007, VN1004, VN1002, VN1005, VN1001, VN1006**. Trong nhóm Vàng, VN1007 có điểm cao nhất; VN1004 và VN1002 bằng điểm nên 06:30 đứng trước 06:55.

Nếu hai người cùng hạng, điểm và giờ, tiêu chí cuối là mã tăng dần, ví dụ `VN0001` trước `VN0002`.

## 4. Hai cách làm sai và kết quả sai

- **So trực tiếp tên hạng như chuỗi:** thứ tự chữ cái không phải thứ tự quyền lợi. Ví dụ `"Bạc"` có thể đứng trước `"Bạch kim"` khi so chuỗi, trong khi đúng ra Bạch kim phải đứng trước. `"Thường"` cũng có thể đứng trước `"Vàng"` theo thứ tự chữ cái, trái nghiệp vụ. Vì vậy phải đổi hạng sang số bằng `TIER_RANK`.
- **Dùng `(hạng, điểm, giờ)` cùng `reverse=True`:** đảo toàn bộ tiêu chí. Điểm cao có thể đứng trước nhưng giờ check-in cũng bị đảo thành muộn trước sớm; hạng cũng bị đảo theo thứ tự chuỗi. Trong nhóm Vàng cùng 88.000 điểm, VN1002 lúc 06:55 sẽ đứng trước VN1004 lúc 06:30, ngược yêu cầu. Cách đúng là dùng khóa tăng dần `(TIER_RANK, -điểm, giờ, mã)` và không dùng `reverse=True`.

## 5. Big-O

Gọi `n` là số hành khách chờ:
- `priority_list`: tạo khóa và sắp xếp bằng `sorted()`, thời gian **O(n log n)**, bộ nhớ phụ **O(n)**. Một lần tra `TIER_RANK` trung bình **O(1)** vì `dict` dùng bảng băm: tính hash của khóa và truy cập bucket trung bình không phụ thuộc tuyến tính vào số phần tử.
- `upgrade`: xếp ưu tiên **O(n log n)**, lấy `k` người đầu và tạo tập mã **O(k)**, lọc danh sách gốc **O(n)**. Tổng thời gian **O(n log n)**, bộ nhớ phụ **O(n + k)** (danh sách ưu tiên và kết quả).
- Không dùng `list.sort()`; `sorted()` tạo danh sách mới nên không làm thay đổi thứ tự đăng ký ban đầu khi chỉ xem ưu tiên.
