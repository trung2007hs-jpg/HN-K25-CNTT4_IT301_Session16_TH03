"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""

from datetime import datetime, time


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()
    if (
        len(time_text) != 5
        or time_text[2] != ":"
        or not all("0" <= char <= "9" for char in time_text[:2])
        or not all("0" <= char <= "9" for char in time_text[3:])
    ):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    try:
        parsed_time = datetime.strptime(time_text, "%H:%M").time()
    except ValueError:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    if not time(8, 0) <= parsed_time <= time(23, 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target_code = code.strip().casefold()
    for show in shows:
        if show[0].casefold() == target_code:
            return show
    raise ValueError(f"Không có suất {code.strip().upper()}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    show_code = code.strip().upper()
    if not show_code or any(show[0].casefold() == show_code.casefold() for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")
    film_name = film.strip()
    if not film_name:
        raise ValueError("Tên phim không được để trống")
    show_time = check_time(time_text)
    seat_text = seats_text.strip()
    if not seat_text or not all("0" <= char <= "9" for char in seat_text):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    seats = int(seat_text)
    if seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    # Chỉ thêm sau khi mọi dữ liệu đã hợp lệ để lỗi không làm đổi lịch.
    shows.append([show_code, film_name, show_time, seats])
    return show_code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Kiểu xếp phải là 'gio' hoặc 'ghe'")
    ordered_shows = shows.copy()
    pass_count = 0
    for pass_index in range(len(ordered_shows) - 1):
        pass_count += 1
        swapped = False
        # Mỗi lượt so sánh hai suất liền kề; phần cuối đã đúng chỗ thì bỏ qua.
        last_index = len(ordered_shows) - 1 - pass_index
        for index in range(last_index):
            left = ordered_shows[index]
            right = ordered_shows[index + 1]
            if mode == "gio":
                left_time = datetime.strptime(left[2], "%H:%M").time()
                right_time = datetime.strptime(right[2], "%H:%M").time()
                out_of_order = (
                    left_time > right_time
                    or (left_time == right_time and left[0].casefold() > right[0].casefold())
                )
            else:
                out_of_order = (
                    left[3] < right[3]
                    or (left[3] == right[3] and left[0].casefold() > right[0].casefold())
                )
            if out_of_order:
                ordered_shows[index], ordered_shows[index + 1] = right, left
                swapped = True
        # Không đổi chỗ trong lượt này nghĩa là đã xếp xong.
        if not swapped:
            break
    return ordered_shows, pass_count


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    quantity_text = qty_text.strip()
    if not quantity_text or not all("0" <= char <= "9" for char in quantity_text):
        raise ValueError("Số vé phải từ 1 đến 10")
    quantity = int(quantity_text)
    if quantity < 1 or quantity > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if quantity > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= quantity
    return show[3]
