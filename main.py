"""Chương trình menu dòng lệnh lịch hẹn Vinmec. Chạy: python main.py"""
from lich_hen import make_appointments, book, cancel, clean_v1, clean_v2, benchmark

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINMEC - LỊCH HẸN KHÁM =====")
    print("1. Đặt lịch")
    print("2. Hủy lịch")
    print("3. Dọn lịch đã hủy")
    print("4. Xem lịch hẹn")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_clean_menu():
    """In menu phụ chọn giải pháp dọn lịch."""
    print("1. Giải pháp 1  2. Giải pháp 2")


def do_clean(appointments):
    """Chức năng 3: chọn giải pháp 1 hoặc 2 rồi dọn lịch đã hủy."""
    show_clean_menu()
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        removed = clean_v1(appointments)
    elif choice == "2":
        removed = clean_v2(appointments)
    else:
        print("Lựa chọn không hợp lệ.")
        return
    print(f"Đã dọn {removed} lịch hủy. Còn {len(appointments)} lịch hẹn.")


def do_book(appointments):
    """Chức năng 1: đọc tên rồi đặt lịch mới."""
    name = input("Tên bệnh nhân: ")
    try:
        code = book(appointments, name)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã đặt {code} cho {name.strip()}.")


def do_cancel(appointments):
    """Chức năng 2: đọc mã rồi hủy lịch tương ứng."""
    code = input("Mã lịch hẹn: ")
    try:
        cancelled_code = cancel(appointments, code)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã hủy {cancelled_code}.")


def do_view(appointments):
    """Chức năng 4: in toàn bộ lịch hẹn theo thứ tự đặt."""
    for code, name, status in appointments:
        print(f"{code} | {name} | {status}")


def do_benchmark():
    """Chức năng 5: đo và in bảng so sánh hai giải pháp."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms1, ms2 in benchmark(SIZES):
        print(f"{n} | {ms1:.1f} | {ms2:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    appointments = make_appointments()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            do_book(appointments)
        elif choice == "2":
            do_cancel(appointments)
        elif choice == "3":
            do_clean(appointments)
        elif choice == "4":
            do_view(appointments)
        elif choice == "5":
            do_benchmark()
        elif choice == "6":
            print("Đã đóng sổ lịch hẹn. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
