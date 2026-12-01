# Phân tích và thiết kế: kiểm tra mã vận đơn trùng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| :--- | :--- | :--- | :--- |
| has_duplicate_v1(codes) | codes: list[str] (danh sách các mã vận đơn) | bool: True nếu có mã trùng sau chuẩn hóa, False nếu không có mã trùng | - Bẫy 1 (khác hoa/thường, khoảng trắng): True<br>- Bẫy 2 (trùng ở hai đầu): True<br>- Bẫy 3: Không làm thay đổi list codes gốc<br>- Bẫy 4 (rỗng [] hoặc 1 phần tử): False<br>- Bẫy 5 (100.000 mã): False (nhưng chạy rất chậm) |
| has_duplicate_v2(codes) | codes: list[str] (danh sách các mã vận đơn) | bool: True nếu có mã trùng sau chuẩn hóa, False nếu không có mã trùng | - Bẫy 1 (khác hoa/thường, khoảng trắng): True<br>- Bẫy 2 (trùng ở hai đầu): True<br>- Bẫy 3: Không làm thay đổi list codes gốc<br>- Bẫy 4 (rỗng [] hoặc 1 phần tử): False<br>- Bẫy 5 (100.000 mã): False (nhanh, dưới 3 giây) |
| print_check_message(codes) | codes: list[str] (danh sách các mã vận đơn) | str: "Không có mã trùng, in N vận đơn." hoặc "Phát hiện mã vận đơn trùng, dừng in." | - Bẫy 1, 2: "Phát hiện mã vận đơn trùng, dừng in."<br>- Bẫy 3: Giữ nguyên codes<br>- Bẫy 4: [] trả về "Chưa có vận đơn để in."; 1 mã trả về "Không có mã trùng, in 1 vận đơn."<br>- Bẫy 5: Trả về "Không có mã trùng, in 100000 vận đơn." trong < 3s |


## 2. Giải pháp 1

Ý tưởng:
Tạo một danh sách mới chứa toàn bộ các mã đã được chuẩn hóa qua normalize_code để giữ nguyên danh sách đầu vào. Sau đó dùng hai vòng lặp lồng nhau để so sánh từng cặp mã (i, j) với j > i. Nếu phát hiện một cặp bằng nhau thì trả về True ngay lập tức, ngược lại hết vòng lặp trả về False.

Minh họa trên ví dụ ở mục 1:
Với danh sách ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]:
- Chuẩn hóa thành ["SPX0001", "SPX0002", "SPX0003", "SPX0002"].
- i = 0 ("SPX0001"): so với "SPX0002", "SPX0003", "SPX0002" -> đều khác.
- i = 1 ("SPX0002"): so với "SPX0003" (khác), so với "SPX0002" ở vị trí 3 -> giống nhau -> trả về True.

Mã giả:
text
HÀM has_duplicate_v1(codes):
    n = độ_dài(codes)
    NẾU n < 2 THÌ TRẢ VỀ False
    normalized = danh sách mới gồm normalize_code(c) với mọi c trong codes
    VỚI i từ 0 đến n - 1:
        VỚI j từ i + 1 đến n - 1:
            NẾU normalized[i] == normalized[j] THÌ
                TRẢ VỀ True
    TRẢ VỀ False



## 3. Giải pháp 2

Ý tưởng:
Chuẩn hóa tất cả các mã sang một danh sách mới rồi dùng hàm sorted() để sắp xếp tăng dần. Sau khi sắp xếp, các mã giống nhau (nếu có) chắc chắn sẽ nằm cạnh nhau. Chỉ cần duyệt một vòng lặp để kiểm tra hai phần tử liền kề có bằng nhau hay không.

Minh họa trên ví dụ ở mục 1:
Với danh sách ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]:
- Chuẩn hóa thành ["SPX0001", "SPX0002", "SPX0003", "SPX0002"].
- Sắp xếp tăng dần được ["SPX0001", "SPX0002", "SPX0002", "SPX0003"].
- Duyệt liền kề: "SPX0001" != "SPX0002"; tiếp theo "SPX0002" == "SPX0002" -> trả về True.

Mã giả:
text
HÀM has_duplicate_v2(codes):
    n = độ_dài(codes)
    NẾU n < 2 THÌ TRẢ VỀ False
    sorted_codes = sắp_xếp(normalize_code(c) với mọi c trong codes)
    VỚI i từ 0 đến n - 2:
        NẾU sorted_codes[i] == sorted_codes[i + 1] THÌ
            TRẢ VỀ True
    TRẢ VỀ False



## 4. Đo thời gian bằng timeit

Đo trung bình thời gian chạy (5 lần lặp) với lô không có mã trùng (trường hợp xấu nhất):

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
| :--- | :--- | :--- |
| 1.000 | 0.051149 | 0.000659 |
| 2.000 | 0.188556 | 0.000691 |
| 4.000 | 0.590643 | 0.001100 |

Phiên bản Python và máy đo:
- Phiên bản Python: Python 3.14.5
- Máy đo: Windows 11, CPU AMD64 (AuthenticAMD).


## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
| :--- | :--- | :--- |
| Thời gian (Big-O) | $O(n^2)$ | $O(n \log n)$ |
| Bộ nhớ phụ (Big-O) | $O(n)$ (do tạo list normalized) | $O(n)$ (do tạo list sorted_codes) |
| Kết quả đo | Tăng rất nhanh theo $n$ (từ 0.05s lên 0.59s khi $n$ từ 1.000 lên 4.000) | Rất nhanh và tăng chậm (~0.001s ở $n = 4.000$) |
| Dễ đọc, dễ bảo trì | Dễ hiểu, code ngắn gọn | Dễ đọc, ngắn gọn, tận dụng sorted() có sẵn |
| Phù hợp với bối cảnh | Không phù hợp cho lô 100.000 vận đơn vì sẽ quá 3 giây | Phù hợp với lô 100.000 vận đơn, đáp ứng tốt yêu cầu dưới 3 giây |

Giải pháp được chọn và lý do:
Chọn Giải pháp 2 (has_duplicate_v2) cho hàm print_check_message.
Lý do: Theo bảng so sánh, cả hai giải pháp đều tốn bộ nhớ phụ $O(n)$ và giữ nguyên list gốc, nhưng Giải pháp 2 có độ phức tạp thời gian $O(n \log n)$ nhanh hơn hẳn $O(n^2)$ của Giải pháp 1. Khi $n$ tăng lên 100.000 vận đơn, Giải pháp 1 không thể chạy kịp trong 3 giây, còn Giải pháp 2 xử lý rất nhanh và vẫn dễ đọc, dễ bảo trì.


## 6. Chạy tay

Chạy tay trên lô ở bẫy 2: ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]

| Bước | Giải pháp 1 | Giải pháp 2 |
| :--- | :--- | :--- |
| Bước 1 | Chuẩn hóa list thành ["SPX0009", "SPX0001", "SPX0002", "SPX0009"] | Chuẩn hóa list thành ["SPX0009", "SPX0001", "SPX0002", "SPX0009"] |
| Bước 2 | i = 0, j = 1: so "SPX0009" và "SPX0001" -> khác | Sắp xếp thành ["SPX0001", "SPX0002", "SPX0009", "SPX0009"] |
| Bước 3 | i = 0, j = 2: so "SPX0009" và "SPX0002" -> khác | i = 0: so "SPX0001" và "SPX0002" -> khác |
| Bước 4 | i = 0, j = 3: so "SPX0009" và "SPX0009" -> trùng, trả về True | i = 1: so "SPX0002" và "SPX0009" -> khác |
| Bước 5 | *(dừng)* | i = 2: so "SPX0009" và "SPX0009" -> trùng, trả về True |

Số lần so sánh hai mã: giải pháp 1 thực hiện 3 lần so sánh; giải pháp 2 thực hiện 3 lần so sánh ở vòng duyệt liền kề (chưa tính các phép so sánh bên trong sorted()).
