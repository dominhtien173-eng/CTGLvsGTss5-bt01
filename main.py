
# main.py

from tich_diem import SAMPLE_BILLS, total_points, count_big, largest, tier


def format_money(amount):
    """
    Định dạng tiền Việt Nam bằng dấu chấm.
    Ví dụ: 95000 -> 95.000đ
    """
    return f"{amount:,}".replace(",", ".") + "đ"


def show_menu():
    """
    Hiển thị menu chính.
    """
    print("\n===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """
    Hiển thị lịch sử hóa đơn và tổng điểm.
    """
    if not bills:
        print("Chưa có hóa đơn nào.")
        print("Điểm: 0 - Hạng: Thành viên")
        return

    # Hiển thị từng hóa đơn theo thứ tự
    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {format_money(amount)}")

    # Tính tổng điểm bằng hàm đệ quy
    points = total_points(bills)

    # Xác định hạng thành viên
    member_tier = tier(points)

    print(f"Điểm: {points} - Hạng: {member_tier}")


def add_bill(bills):
    """
    Nhập và thêm hóa đơn mới.
    """
    try:
        amount = int(input("Số tiền hóa đơn (đồng): "))

        if amount < 1000 or amount > 5000000:
            print(
                "Lỗi: Số tiền phải là số nguyên "
                "từ 1.000 đến 5.000.000"
            )
            return

        # Thêm hóa đơn vào cuối danh sách
        bills.append(amount)

        # Tính lại tổng điểm
        points = total_points(bills)

        print(
            f"Đã thêm hóa đơn {format_money(amount)}. "
            f"Điểm mới: {points}."
        )

    except ValueError:
        print(
            "Lỗi: Số tiền phải là số nguyên "
            "từ 1.000 đến 5.000.000"
        )


def count_large_bills(bills):
    """
    Nhập ngưỡng và đếm hóa đơn lớn.
    """
    try:
        threshold = int(input("Ngưỡng (đồng): "))

        if threshold <= 0:
            print("Lỗi: Ngưỡng phải là số nguyên dương")
            return

        # Gọi hàm đệ quy
        result = count_big(bills, threshold)

        print(
            f"Có {result} hóa đơn từ "
            f"{format_money(threshold)} trở lên."
        )

    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")


def show_largest_bill(bills):
    """
    Hiển thị hóa đơn lớn nhất.
    """
    result = largest(bills)

    if result is None:
        print("Chưa có hóa đơn nào.")
    else:
        print(f"Hóa đơn lớn nhất: {format_money(result)}")


def main():
    """
    Hàm chính điều khiển chương trình.
    """
    # Tạo lịch sử riêng để không làm thay đổi dữ liệu mẫu
    bills = SAMPLE_BILLS.copy()

    while True:
        show_menu()

        try:
            choice = int(input("Chọn chức năng (1-5): "))

        except ValueError:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )
            continue

        if choice == 1:
            show_history(bills)

        elif choice == 2:
            add_bill(bills)

        elif choice == 3:
            count_large_bills(bills)

        elif choice == 4:
            show_largest_bill(bills)

        elif choice == 5:
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


# Chạy chương trình
if __name__ == "__main__":
    main()
