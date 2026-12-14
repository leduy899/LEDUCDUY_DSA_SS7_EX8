"""Nghiệp vụ dọn lịch hẹn khám đã hủy của bệnh viện Vinmec.

Lịch hẹn là tuple (mã, tên bệnh nhân, trạng thái), trạng thái là "chờ khám" hoặc "đã hủy".
Danh sách lịch hẹn là list theo thứ tự đặt. Không dùng dict, set.
"""
import timeit

WAITING = "chờ khám"
CANCELLED = "đã hủy"
SAMPLE = [
    ("VM001", "Nguyễn An", WAITING), ("VM002", "Trần Bình", CANCELLED), ("VM003", "Lê Chi", CANCELLED),
    ("VM004", "Phạm Dũng", WAITING), ("VM005", "Hoàng Em", CANCELLED), ("VM006", "Vũ Giang", WAITING),
]


def make_appointments():
    """Có sẵn. Trả về bản sao các lịch hẹn mẫu."""
    return SAMPLE[:]


def make_big_appointments(n):
    """Có sẵn. n lịch hẹn giả lập, cứ 3 lịch có 1 lịch đã hủy."""
    return [("VM%06d" % k, "Bệnh nhân", CANCELLED if k % 3 == 0 else WAITING) for k in range(n)]


def book(appointments, name):
    """Đặt lịch cho bệnh nhân (tên bỏ khoảng trắng hai đầu, trống báo ValueError("Tên bệnh nhân không được để trống")).
    Mã mới = "VM" + số lớn nhất đang có cộng 1, đủ 3 chữ số (danh sách rỗng: VM001). Trả về mã mới."""
    name = name.strip()
    if not name:
        raise ValueError("Tên bệnh nhân không được để trống")
    # Tìm số lớn nhất trong các mã đang có (mã rỗng thì số lớn nhất là 0).
    max_number = 0
    for code, _, _ in appointments:
        number = int(code[2:])
        if number > max_number:
            max_number = number
    new_code = "VM%03d" % (max_number + 1)
    appointments.append((new_code, name, WAITING))
    return new_code


def cancel(appointments, code):
    """Chuyển lịch sang "đã hủy". Không có mã: ValueError("Không tìm thấy lịch hẹn"); đã hủy rồi: ValueError("Lịch hẹn đã hủy trước đó")."""
    # Chuẩn hóa mã: bỏ khoảng trắng hai đầu và không phân biệt hoa/thường.
    code = code.strip().upper()
    for index, (existing_code, name, status) in enumerate(appointments):
        if existing_code == code:
            if status == CANCELLED:
                raise ValueError("Lịch hẹn đã hủy trước đó")
            appointments[index] = (existing_code, name, CANCELLED)
            return existing_code
    raise ValueError("Không tìm thấy lịch hẹn")


def clean_v1(appointments):
    """Giải pháp 1. Xóa mọi lịch "đã hủy" ngay trên list (giữ thứ tự lịch còn lại). Trả về số lịch đã xóa."""
    removed = 0
    index = 0
    while index < len(appointments):
        if appointments[index][2] == CANCELLED:
            # Xóa tại chỗ: các phần tử phía sau bị dời lên một vị trí.
            del appointments[index]
            removed += 1
            # Không tăng index để kiểm tra lại phần tử vừa dời lên (tránh bỏ sót 2 lịch hủy liền nhau).
        else:
            index += 1
    return removed


def clean_v2(appointments):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt; 200.000 lịch trong 1 giây."""
    # Dùng hai con trỏ: con trỏ ghi (write) dồn các lịch còn lại lên đầu list.
    write = 0
    for read in range(len(appointments)):
        if appointments[read][2] != CANCELLED:
            appointments[write] = appointments[read]
            write += 1
    removed = len(appointments) - write
    # Cắt bỏ phần đuôi còn sót lại sau khi đã dồn.
    del appointments[write:]
    return removed


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên bản mới make_big_appointments(n) cho mỗi lần đo: đo bằng timeit mỗi giải pháp (ms). Trả về list bộ (n, ms 1, ms 2)."""
    results = []
    for n in sizes:
        # Mỗi lần đo tạo một bản mới để hai giải pháp nhận cùng dữ liệu đầu vào.
        ms1 = timeit.timeit(lambda: clean_v1(make_big_appointments(n)), number=number) / number * 1000.0
        ms2 = timeit.timeit(lambda: clean_v2(make_big_appointments(n)), number=number) / number * 1000.0
        results.append((n, ms1, ms2))
    return results
