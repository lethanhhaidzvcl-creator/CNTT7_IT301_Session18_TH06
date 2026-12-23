"""Chương trình menu dòng lệnh danh sách chờ nâng hạng Vietnam Airlines."""
from nang_hang import make_waitlist, add_passenger, priority_list, upgrade


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETNAM AIRLINES - CHỜ NÂNG HẠNG VN220 =====")
    print("1. Xem danh sách ưu tiên")
    print("2. Thêm hành khách chờ")
    print("3. Cấp ghế Thương gia")
    print("4. Thoát")


def show_rows(rows):
    """In từng hành khách theo định dạng đề bài."""
    for k, (code, name, tier, points, time) in enumerate(rows, 1):
        print("%d. %s %s | %s | %d điểm | %s" % (k, code, name, tier, points, time))


def main():
    """Vòng lặp menu; lỗi một thao tác không làm dừng chương trình."""
    waitlist = make_waitlist()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            show_rows(priority_list(waitlist))
        elif choice == "2":
            try:
                code = input("Mã hành khách: ")
                name = input("Tên: ")
                tier = input("Hạng thẻ: ")
                points = input("Điểm tích lũy: ")
                checkin = input("Giờ check-in (HH:MM): ")
                added_code = add_passenger(waitlist, code, name, tier, points, checkin)
                print("Đã thêm " + added_code)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            try:
                seats_text = input("Số ghế trống: ")
                upgraded = upgrade(waitlist, seats_text)
                print("Được nâng hạng:")
                show_rows(upgraded)
                print("Còn %d hành khách chờ" % len(waitlist))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
