"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            
            case "1":
                print("1. Theo giờ chiếu")
                print("2. Theo ghế trống")
                sort_choice = input("Xếp theo (1-2): ").strip()
                match sort_choice:
                    case "1":
                        mode = "gio"
                    case "2":
                        mode = "ghe"
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                        continue
                ordered_shows, pass_count = sort_shows(shows, mode)
                for show in ordered_shows:
                    code, film, show_time, seats = show
                    seat_text = "Hết vé" if seats == 0 else f"{seats} ghế trống"
                    print(f"{code} | {show_time} | {film} | {seat_text}")
                print(f"(xếp xong sau {pass_count} lượt)")

            case "2":
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                time_text = input("Giờ chiếu (HH:MM): ")
                seats_text = input("Số ghế trống: ")
                try:
                    added_code = add_show(shows, code, film, time_text, seats_text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Đã thêm suất {added_code}")

            case "3":
                code = input("Mã suất: ")
                qty_text = input("Số vé: ")
                try:
                    seats_left = book(shows, code, qty_text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Đặt vé thành công. Còn {seats_left} ghế")

            case "4":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
