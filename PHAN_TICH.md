# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `make_shows` | Không | List 5 suất mẫu | — |
| `check_time` | Chuỗi giờ | Chuỗi `HH:MM` đã bỏ khoảng trắng | Sai dạng/phạm vi: `Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59` |
| `find_show` | List suất, mã | Bản ghi tìm được | Không có mã: `Không có suất <mã>` |
| Xem / `sort_shows` | Menu `1`; mode `gio`/`ghe` | List mới, số lượt; in suất và `Hết vé` nếu 0 ghế | Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| Thêm / `add_show` | Mã, phim, giờ, ghế (chuỗi) | Thêm suất; in mã viết hoa | Mã trống/trùng, phim rỗng, giờ sai, ghế ngoài 0–200 |
| Đặt vé / `book` | Mã, số vé (chuỗi) | Trừ ghế; in số ghế còn | Mã không có, vé ngoài 1–10 hoặc vượt ghế; lỗi không đổi số ghế |
| Thoát | Menu `4` | In `Tạm biệt!` | — |

## 2. Luồng chương trình (cả menu phụ)

Tạo lịch mẫu → lặp menu chính (`match/case`):
1. Xem: hiện menu phụ → chọn `gio`/`ghe` → gọi `sort_shows` → in từng suất và số lượt.
2. Thêm: đọc 4 trường → gọi `add_show` → in thành công hoặc `Lỗi: ...`.
3. Đặt vé: đọc mã/số vé → gọi `book` → in số ghế còn hoặc `Lỗi: ...`.
4. Thoát; lựa chọn khác báo lỗi rồi lặp lại. Hàm nghiệp vụ chỉ xử lý dữ liệu, không `input()`/`print()`.

## 3. Hàm so sánh cho hai cách xếp

Mã suất so sánh không phân biệt hoa thường.

- Theo giờ: `a` đứng trước `b` nếu giờ `a` sớm hơn, hoặc giờ bằng nhau và mã `a` nhỏ hơn.
- Theo ghế: `a` đứng trước `b` nếu `a` còn nhiều ghế hơn, hoặc ghế bằng nhau và mã `a` nhỏ hơn.

Hai điều kiện đổi chỗ tương ứng: giờ `a > b` hoặc giờ bằng nhau và mã `a > b`; ghế `a < b` hoặc ghế bằng nhau và mã `a > b`.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

Tạo bản sao list; mỗi lượt đặt `swapped = False`, so sánh từng cặp liền kề và đổi chỗ nếu sai thứ tự. Có đổi chỗ thì bật cờ. Kết thúc lượt, cờ `False` thì dừng; nếu không, lượt sau bỏ qua phần tử cuối đã đúng chỗ. Trả list mới và số lượt đã chạy.

**Lưu đồ:**

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép list; lượt = 0]
    B --> C[Lượt mới; lượt++; cờ = False]
    C --> D{Còn cặp liền kề?}
    D -- Có --> E{Sai thứ tự?}
    E -- Có --> F[Đổi chỗ; cờ = True]
    E -- Không --> G[Tăng chỉ số]
    F --> G
    G --> D
    D -- Không --> H{Đã đổi chỗ?}
    H -- Có --> C
    H -- Không --> I([Trả list mới và số lượt])
```

Chạy tay theo giờ, list ghi bằng mã; ban đầu: `[S1,S2,S3,S4,S5]` tương ứng `19:30, 09:15, 14:00, 10:45, 21:50`.

| Lượt | Các đổi chỗ trong lượt | List cuối lượt | Cờ `swapped` |
|---:|---|---|---|
| 1 | S1↔S2, S1↔S3, S1↔S4 | `[S2,S3,S4,S1,S5]` | `True` |
| 2 | S3↔S4 | `[S2,S4,S3,S1,S5]` | `True` |
| 3 | Không có | `[S2,S4,S3,S1,S5]` | `False` — dừng |

Lượt 3 cần chạy để xác nhận không còn cặp sai thứ tự; nếu dừng ngay sau lượt 2 thì chưa biết list đã hoàn toàn xếp xong. Vì vậy mẫu cần 3 lượt; list đã xếp sẵn dừng sau lượt không đổi chỗ đầu tiên.
