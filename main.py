"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(render(hall))
            free_seats, total_seats = free_count(hall)
            print(f"Còn trống {free_seats}/{total_seats} ghế")

        elif choice == "2":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                seat_name = book(hall, seat_input)
                print(f"Đã đặt ghế {seat_name}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                seat_name = cancel(hall, seat_input)
                print(f"Đã hủy ghế {seat_name}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            count_input = input("Số người: ").strip()
            try:
                if count_input.startswith(("+", "-")):
                    raise ValueError("Số người phải là số nguyên từ 1 đến 10")
                num_people = int(count_input)
                if not (1 <= num_people <= 10):
                    raise ValueError("Số người phải là số nguyên từ 1 đến 10")
                suggestion = find_block(hall, num_people)
                if suggestion is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    print(f"Gợi ý: {suggestion[0]} đến {suggestion[1]}")
            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")

        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()