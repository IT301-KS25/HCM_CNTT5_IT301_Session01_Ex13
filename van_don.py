"""Kiểm tra mã vận đơn trùng trước khi in nhãn giao hàng trên Shopee."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã vận đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def has_duplicate_v1(codes):
    """Giải pháp 1: So sánh từng cặp mã sau khi chuẩn hóa.

    Ý tưởng: Tạo danh sách mới chứa các mã đã chuẩn hóa để không làm thay đổi
    list gốc, sau đó dùng hai vòng lặp lồng nhau kiểm tra từng cặp (i, j).
    Độ phức tạp: Thời gian O(n^2), Bộ nhớ phụ O(n).
    """
    n = len(codes)
    if n < 2:
        return False

    normalized = [normalize_code(code) for code in codes]
    for i in range(n):
        for j in range(i + 1, n):
            if normalized[i] == normalized[j]:
                return True
    return False


def has_duplicate_v2(codes):
    """Giải pháp 2: Chuẩn hóa, sắp xếp rồi so sánh các phần tử liền kề.

    Ý tưởng: Chuẩn hóa các mã sang một danh sách mới, sắp xếp tăng dần bằng
    sorted() để các mã giống nhau đứng cạnh nhau, rồi duyệt một vòng kiểm tra.
    Độ phức tạp: Thời gian O(n log n), Bộ nhớ phụ O(n).
    """
    n = len(codes)
    if n < 2:
        return False

    sorted_codes = sorted(normalize_code(code) for code in codes)
    for i in range(n - 1):
        if sorted_codes[i] == sorted_codes[i + 1]:
            return True
    return False


def print_check_message(codes):
    """Trả về thông báo trước khi in, dùng giải pháp 2 (sắp xếp + duyệt liền kề).

    Độ phức tạp: Thời gian O(n log n), Bộ nhớ phụ O(n).
    """
    if len(codes) == 0:
        return "Chưa có vận đơn để in."
    if has_duplicate_v2(codes):
        return "Phát hiện mã vận đơn trùng, dừng in."
    return f"Không có mã trùng, in {len(codes)} vận đơn."


if __name__ == "__main__":
    batch = ["SPX0001", "SPX0002", "SPX0003", "SPX0004", "SPX0005"]
    print("Lô 5 vận đơn:", has_duplicate_v1(batch), has_duplicate_v2(batch), "|", print_check_message(batch))
    typed = ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]
    print("Lô nhập tay:", has_duplicate_v1(typed), has_duplicate_v2(typed), "|", print_check_message(typed))
    ends = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    print("Trùng ở hai đầu:", has_duplicate_v1(ends), has_duplicate_v2(ends))
    print("Lô sau khi kiểm tra:", ends)
    print("Lô 1 vận đơn:", print_check_message(["SPX0001"]))
    print("Lô rỗng:", print_check_message([]))
