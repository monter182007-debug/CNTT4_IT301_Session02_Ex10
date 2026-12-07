### A. Các biến cần lưu trữ

1. `current_len` (Độ dài chuỗi đang xét): Bắt đầu bằng `1` (vì ngày đầu tiên đứng một mình đã là chuỗi dài `1`).
2. `current_start` (Ngày bắt đầu của chuỗi đang xét - tính từ `1`): Bắt đầu bằng `1`.
3. `max_len` (Độ dài chuỗi tăng dài nhất từng gặp): Bắt đầu bằng `1`.
4. `best_start` (Ngày bắt đầu của chuỗi dài nhất từng gặp - tính từ `1`): Bắt đầu bằng `1`.
5. `comparisons` (Số lần so sánh): Bắt đầu bằng `0`, mỗi lần so sánh hai ngày liền nhau thì cộng thêm `1`.

### B. Khi nào cập nhật chuỗi dài nhất & Cách trị "Bẫy 3"?

Đây là điểm mấu chốt nhất trong thiết kế:

- **Thời điểm cập nhật:** Kiểm tra và cập nhật `max_len` ngay tại thời điểm chuỗi đang xét vừa được nối dài (tức là ngay bên trong nhánh `if revenues[i] > revenues[i - 1]:`).
- **Tại sao lại làm vậy mà không đợi đến khi chuỗi bị ngắt?**
  - **Lý do 1 (Xử lý Bẫy 3 - Chuỗi kéo dài tới ngày cuối):** Nếu đợi đến khi chuỗi bị ngắt (`else`) mới cập nhật `max_len`, thì với mảng như `[4, 6, 2, 3, 5, 8]`, chuỗi `2 -> 3 -> 5 -> 8` chạy thẳng tới phần tử cuối cùng mà không hề gặp lệnh `else` nào nữa. Kết quả là chuỗi dài nhất bị bỏ sót! Cập nhật ngay khi chuỗi tăng lên giúp đảm bảo đến ngày cuối cùng, `max_len` luôn giữ giá trị mới nhất.
  - **Lý do 2 (Xử lý Bẫy 2 - Hai chuỗi dài bằng nhau):** Đề yêu cầu nếu có 2 chuỗi dài bằng nhau thì chọn chuỗi sớm hơn. Do đó, chỉ cập nhật khi `current_len > max_len` (dấu lớn hơn hẳn `>`, không dùng `>=`). Nhờ vậy, nếu gặp một chuỗi đến sau có độ dài bằng `max_len`, nó sẽ không ghi đè lên kết quả cũ.

## 6. Bảng chạy tay minh họa trên ví dụ Mục 1

| Ngày (`i`) | Doanh thu | So sánh          | Hành động                | `cur_len` | `cur_start` | `max_len` | `best_start` | `cmp` |
| :--------: | :-------: | :--------------- | :----------------------- | :-------: | :---------: | :-------: | :----------: | :---: |
|  1 (`0`)   |    12     | Khởi tạo         | Bắt đầu chuỗi            |     1     |      1      |     1     |      1       |   0   |
|  2 (`1`)   |    15     | `15 > 12` (Đúng) | Nối dài, cập nhật max    |     2     |      1      |     2     |      1       |   1   |
|  3 (`2`)   |    15     | `15 > 15` (Sai)  | Đứt chuỗi (Bẫy 1), reset |     1     |      3      |     2     |      1       |   2   |
|  4 (`3`)   |    18     | `18 > 15` (Đúng) | Nối dài (`2 == max_len`) |     2     |      3      |     2     |      1       |   3   |
|  5 (`4`)   |    21     | `21 > 18` (Đúng) | Nối dài, cập nhật max    |     3     |      3      |     3     |      3       |   4   |
|  6 (`5`)   |    25     | `25 > 21` (Đúng) | Nối dài, cập nhật max    |     4     |      3      |     4     |      3       |   5   |
|  7 (`6`)   |    20     | `20 > 25` (Sai)  | Đứt chuỗi, reset         |     1     |      7      |     4     |      3       |   6   |
|  8 (`7`)   |    22     | `22 > 20` (Đúng) | Nối dài (`2 < 4`)        |     2     |      7      |     4     |      3       |   7   |
|  9 (`8`)   |    30     | `30 > 22` (Đúng) | Nối dài (`3 < 4`)        |     3     |      7      |     4     |      3       |   8   |

## Mã giả của `longest_growth_streak`

```text
Nếu danh sách revenues rỗng:
    trả về (0, None, 0)

Khởi tạo:
    current_len = 1, current_start = 1
    max_len = 1, best_start = 1
    comparisons = 0

Duyệt i từ 1 đến len(revenues) - 1:
    comparisons = comparisons + 1
    Nếu revenues[i] > revenues[i - 1]:
        current_len = current_len + 1
        Nếu current_len > max_len:
            max_len = current_len
            best_start = current_start
    Ngược lại (revenues[i] <= revenues[i - 1]):
        current_len = 1
        current_start = i + 1

Trả về (max_len, best_start, comparisons)

## Chuỗi ngày giảm liên tiếp dài nhất — Đổi những gì? Có cần duyệt thêm lượt không?

* **Có cần duyệt thêm lượt không?** Không cần, làm chung ngay trong một lượt duyệt duy nhất để giữ thời gian ở mức O(n)
* **Cần đổi / thêm những chỗ nào?**
  * Giữ nguyên vòng lặp `for` duyệt từ `i = 1` đến `n - 1` và giữ nguyên bộ đếm `comparisons` (mỗi cặp ngày liền nhau vẫn chỉ so sánh 1 lần ở mức ý tưởng).
  * Thêm bộ biến riêng cho chuỗi giảm: `dec_len`, `dec_start`, `max_dec_len`, `best_dec_start`.
  * Trong cùng vòng lặp, thêm nhánh kiểm tra điều kiện giảm nghiêm ngặt `revenues[i] < revenues[i - 1]`: nếu đúng thì tăng `dec_len` và cập nhật `max_dec_len` / `best_dec_start` khi `dec_len > max_dec_len`; nếu không giảm (`>=`) thì reset `dec_len = 1` và `dec_start = i + 1`.
```
