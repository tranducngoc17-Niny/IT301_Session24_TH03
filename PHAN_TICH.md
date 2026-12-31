# Phân tích và thiết kế: đối chiếu lời giải ở kho J&T Express

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Chạy thử một lô | Các khối lượng kiện (chuỗi số nguyên từ 1 đến 1000, tối đa 30 kiện) | In lô hàng và kết quả của `second_brute`, `second_fast`, `second_new` | `Khối lượng phải là số nguyên từ 1 đến 1000: <chữ đã nhập>`; `Một lô có tối đa 30 kiện` |
| 2. Đối chiếu bản nhanh | Hạt giống (0–9999), số lô (1–5000) | In số lô sai và lô sai đầu tiên hoặc thông báo khớp tất cả | `Hạt giống phải là số nguyên từ 0 đến 9999`; `Số lô phải là số nguyên từ 1 đến 5000` |
| 3. Đối chiếu bản viết lại | Hạt giống (0–9999), số lô (1–5000) | In số lô sai và lô sai đầu tiên hoặc thông báo khớp tất cả | `Hạt giống phải là số nguyên từ 0 đến 9999`; `Số lô phải là số nguyên từ 1 đến 5000` |
| 4. Đổi khối lượng lớn nhất | Số nguyên từ 1 đến 1000 | In phạm vi khối lượng mới | `Khối lượng lớn nhất phải là số nguyên từ 1 đến 1000` |
| 5. Thoát | Lựa chọn 5 | In `Tạm biệt!` và kết thúc chương trình | Không có |

## 2. Luồng chương trình

1. Khởi tạo khối lượng lớn nhất khi sinh lô là 3.
2. Hiển thị menu và nhận lựa chọn từ người dùng.
3. Xử lý theo chức năng:
   - Chức năng 1: Nhập khối lượng các kiện, kiểm tra dữ liệu, sau đó chạy ba hàm tìm khối lượng lớn thứ hai và in kết quả.
   - Chức năng 2: Nhập hạt giống và số lô, sinh dữ liệu ngẫu nhiên rồi đối chiếu `second_fast` với `second_brute`.
   - Chức năng 3: Nhập hạt giống và số lô, đối chiếu `second_new` với `second_brute`.
   - Chức năng 4: Nhập và cập nhật khối lượng lớn nhất dùng để sinh lô.
   - Chức năng 5: In `Tạm biệt!` và kết thúc chương trình.
4. Nếu dữ liệu nhập sai, chương trình in thông báo lỗi tương ứng.
5. Sau mỗi chức năng, quay lại menu cho đến khi người dùng chọn chức năng 5.

## 3. Chạy tay second_fast trên lô 5 5 3
| Kiện | first | second | Nhánh đã chạy |
|---|---:|---:|---|
| 5 (kiện 1) | 5 | Giá trị khởi tạo | Cập nhật kiện lớn nhất |
| 5 (kiện 2) | 5 | Không đổi | Không được xử lý đúng do điều kiện so sánh |
| 3 | 5 | 3 | Cập nhật khối lượng lớn thứ hai |

Kết quả của bản nhanh là 3, trong khi kết quả đúng phải là 5.

**Dòng mã làm sai:**

Điều kiện so sánh không xử lý trường hợp kiện hiện tại có khối lượng bằng `first`. Ví dụ, nếu code sử dụng điều kiện:

`elif value > second and value < first:`

thì giá trị 5 thứ hai không được đưa vào `second` vì không thỏa mãn `value < first`.

Do đó, thuật toán bỏ sót trường hợp hai kiện cùng nặng nhất.

## 4. Thiết kế second_new

Sử dụng hai biến `first` và `second` để lưu khối lượng lớn nhất và lớn thứ hai.

Giá trị khởi tạo:

- `first = None`
- `second = None`

Cách xử lý từng kiện:

1. Nếu `first` chưa có giá trị hoặc kiện hiện tại lớn hơn `first`, cập nhật `second = first`, sau đó cập nhật `first = value`.
2. Nếu kiện hiện tại nhỏ hơn hoặc bằng `first`, đồng thời `second` chưa có giá trị hoặc kiện hiện tại lớn hơn `second`, cập nhật `second = value`.
3. Nếu không thuộc hai trường hợp trên thì bỏ qua kiện hiện tại.

Đặc biệt, khi kiện hiện tại bằng `first`, vẫn phải xét để cập nhật `second`. Nhờ đó, trường hợp hai kiện cùng nặng nhất được xử lý chính xác.

## 5. Hạt giống và phạm vi giá trị
| Hạt giống | Số lô | Phạm vi | Bản nhanh sai mấy lô | Lô sai đầu tiên |
|---:|---:|---|---:|---|
| 7 | 200 | 1 đến 3 | 63 | Lô 9: `[3, 1, 3, 3, 2]` |
| [Hạt giống thứ hai] | 200 | 1 đến 3 | [Kết quả chạy thực tế] | [Lô sai đầu tiên hoặc không có] |
