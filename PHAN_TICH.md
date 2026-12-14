# Phân tích và thiết kế: lịch hẹn Vinmec

## 1. Input / Output

| Chức năng | Input | Output | Bẫy |
|---|---|---|---|
| `book(apps, name)` | `name: str` | mã mới `code: str`, thêm `(code, name, WAITING)` vào `apps` | `name.strip()==""` → `ValueError("Tên bệnh nhân không được để trống")`; `apps=[]` → `VM001`; mã = max số + 1 |
| `cancel(apps, code)` | `code: str` (strip, upper) | đổi status thành `CANCELLED` tại chỗ, trả `code` | không thấy → `"Không tìm thấy lịch hẹn"`; đã hủy → `"Lịch hẹn đã hủy trước đó"` |
| `clean_v1(apps)` | `apps: list` | `removed: int`, sửa `apps` tại chỗ, giữ thứ tự | 2 lịch hủy liền nhau đều bị xóa |
| `clean_v2(apps)` | `apps: list` | `removed: int`, sửa `apps` tại chỗ, giữ thứ tự | cùng kết quả với GP1 |
| `benchmark(sizes, number)` | `sizes: tuple` | `[(n, ms1, ms2), ...]` | mỗi lần đo dùng bản mới |

## 2. Luồng chương trình

1. `apps = make_appointments()`.
2. Lặp: in menu, đọc `choice`.
3. `choice` 1/2/3/4/5 → gọi `do_book`/`do_cancel`/`do_clean`/`do_view`/`do_benchmark`.
4. `choice=6` → in tạm biệt, thoát.
5. Khác → `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."`.
6. `ValueError` → in `"Lỗi: <thông báo>"`, không dừng.

## 3. Hai giải pháp

### Giải pháp 1 (`clean_v1`) — xóa tại chỗ

- Ý tưởng: duyệt `i`, gặp `apps[i][2]=="đã hủy"` thì `del apps[i]`, **không** tăng `i` (tránh bỏ sót 2 lịch liền nhau).
- Minh họa 6 mẫu (W=chờ, C=hủy): `W C C W C W` → xóa VM002 (dời 4), VM003 (dời 3), VM005 (dời 1) = **8 lần dời**, `removed=3`, còn `VM001, VM004, VM006`.
- Mã giả:
  ```
  i = 0; removed = 0
  while i < len(apps):
      if apps[i][2] == CANCELLED: del apps[i]; removed += 1
      else: i += 1
  return removed
  ```
- Số bước: `O(n·k) ≈ O(n²)` (k = số lịch hủy).

### Giải pháp 2 (`clean_v2`) — hai con trỏ

- Ý tưởng: `write` dồn các lịch còn lại lên đầu, `read` quét một lượt, cuối cùng `del apps[write:]`.
- Minh họa 6 mẫu: giữ 3 lịch → ghi `write` 3 lần, **0 lần dời phần sau**, `removed=3`, còn `VM001, VM004, VM006`.
- Mã giả:
  ```
  write = 0
  for read in range(len(apps)):
      if apps[read][2] != CANCELLED: apps[write] = apps[read]; write += 1
  removed = len(apps) - write; del apps[write:]
  return removed
  ```
- Số bước: `O(n)`.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | `O(n²)`; 46.4 / 179.2 / 982.7 ms | `O(n)`; 14.3 / 46.3 / 77.0 ms |
| Bộ nhớ phụ | `O(1)` | `O(1)` |
| Độ dễ đọc | Dễ, ngắn | Cần hiểu `write`/`read` |
| Dễ bảo trì | Dễ | Dễ |
| Phù hợp cụm phòng khám lớn | Không | Có |

Phiên bản Python, máy đo: Python 3.14.5, macOS.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 10.000 | 46.4 | 14.3 |
| 20.000 | 179.2 | 46.3 |
| 40.000 | 982.7 | 77.0 |

Lựa chọn và lý do: chọn **Giải pháp 2** vì `O(n)`, nhanh hơn nhiều khi `n` lớn (≈12× ở 40.000), vẫn `O(1)` bộ nhớ và sửa đúng tại chỗ.
