
# tich_diem.py

# Danh sách hóa đơn mẫu: cũ trước, mới sau
SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def tier(points):
    """
    Xác định hạng thành viên dựa trên tổng điểm.
    """
    if points >= 200:
        return "Kim cương"
    elif points >= 100:
        return "Vàng"
    elif points >= 50:
        return "Bạc"
    else:
        return "Thành viên"


def total_points(bills):
    """
    Tính tổng điểm bằng đệ quy.

    Mỗi hóa đơn được tính điểm bằng số tiền // 10000.
    """
    # Trường hợp cơ sở: danh sách rỗng
    if not bills:
        return 0

    # Lấy điểm của hóa đơn đầu tiên
    first_points = bills[0] // 10000

    # Tính điểm của phần còn lại
    remaining_points = total_points(bills[1:])

    # Cộng kết quả
    return first_points + remaining_points


def count_big(bills, threshold):
    """
    Đếm số hóa đơn có giá trị lớn hơn hoặc bằng ngưỡng.
    Sử dụng đệ quy, không sử dụng vòng lặp.
    """
    # Trường hợp cơ sở: danh sách rỗng
    if not bills:
        return 0

    # Kiểm tra hóa đơn đầu tiên
    if bills[0] >= threshold:
        current_count = 1
    else:
        current_count = 0

    # Đếm phần còn lại
    remaining_count = count_big(bills[1:], threshold)

    return current_count + remaining_count


def largest(bills):
    """
    Tìm hóa đơn lớn nhất bằng đệ quy.
    Không sử dụng max().
    """
    # Trường hợp cơ sở: danh sách rỗng
    if not bills:
        return None

    # Danh sách chỉ có một hóa đơn
    if len(bills) == 1:
        return bills[0]

    # Tìm giá trị lớn nhất trong phần còn lại
    remaining_largest = largest(bills[1:])

    # So sánh hóa đơn đầu với phần còn lại
    if bills[0] > remaining_largest:
        return bills[0]

    return remaining_largest
