# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output
`digits_value(digits)`

- Đầu vào: chuỗi `str` gồm các chữ số.
- Khi hợp lệ, trả về số nguyên `int`; ví dụ `"2024"` trả về `2024`, `"007"` trả về `7`.
- Chuỗi rỗng hoặc chuỗi có ký tự không thuộc `DIGITS` (chữ, dấu âm, dấu chấm...) trả về `None`.

`parse_amount(text)`
- Đầu vào: chuỗi `str` người dùng nhập.
- Khi hợp lệ, trả về số nguyên `int`. Hàm chấp nhận khoảng trắng ở hai đầu, chữ `đ` ở cuối và dấu chấm phân nhóm đúng; ví dụ `" 20.000 đ "` trả về `20000`.
- Chuỗi `"đ"`, chuỗi rỗng hoặc chỉ có khoảng trắng; nhóm sai như `"1.23.456"`, `".500"`, `"1.000."`, `"1234.567"`, `"1..000"`; và ký tự không hợp lệ như `"12a"`, `"-5.000"`, `"5,000"` đều trả về `None`.
- `"0"` hợp lệ và trả về `0`.

`total_amounts(texts)`
- Đầu vào: danh sách `list[str]`.
- Trả về bộ `(tổng tiền hợp lệ, số dòng không hợp lệ)`.
- Ví dụ `["120.000đ", "85.500", "abc", "1.000.000đ"]` trả về `(1205500, 1)`. Dòng sai không được cộng, chỉ làm tăng số dòng lỗi. Danh sách rỗng trả về `(0, 0)`.

## 2. Ba câu hỏi kiểm tra
`digits_value`
- Trường hợp cơ sở: chuỗi rỗng trả về `None`; chuỗi dài một ký tự được tra trong `DIGITS` và trả về vị trí nếu là chữ số, nếu không thì trả về `None`.
- Phần ghép: gọi đệ quy với chuỗi bỏ ký tự cuối. Nếu kết quả là `v` và chữ số cuối có giá trị `k`, kết quả là `v * 10 + k`. Nếu lời gọi nhỏ hơn trả về `None`, trả về `None` ngay.
- Mỗi lần gọi bỏ một ký tự cuối nên độ dài chuỗi giảm một, cho đến khi còn một ký tự hoặc chuỗi rỗng.

`total_amounts`
- Trường hợp cơ sở: danh sách rỗng trả về `(0, 0)`.
- Phần ghép: phân tích dòng đầu bằng `parse_amount`, đệ quy xử lý phần danh sách còn lại; cộng số tiền nếu dòng hợp lệ hoặc tăng bộ đếm dòng lỗi nếu không hợp lệ.
- Mỗi lần gọi xử lý một phần tử đầu và truyền `texts[1:]`, nên số phần tử giảm một cho đến danh sách rỗng.

## 3. Chạy tay `digits_value("305")` và cách truyền `None`
Các lời gọi đi xuống là:
1. `digits_value("305")` gọi `digits_value("30")`.
2. `digits_value("30")` gọi `digits_value("3")`.
3. `digits_value("3")` là trường hợp cơ sở và trả về `3`.

Khi quay lui:
1. Với `"30"`, lấy giá trị `"3"` nhân 10 rồi cộng chữ số cuối `0`: `3 * 10 + 0 = 30`.
2. Với `"305"`, lấy giá trị `"30"` nhân 10 rồi cộng chữ số cuối `5`: `30 * 10 + 5 = 305`.

Nếu một tầng gặp ký tự lạ, `DIGITS.index(...)` phát sinh `ValueError` và tầng đó trả về `None`. Mỗi tầng phía ngoài kiểm tra kết quả đệ quy; nếu kết quả là `None` thì cũng trả về `None` ngay, không thực hiện phép nhân hay cộng. Ví dụ, khi xử lý `"3a5"`, tầng `"3a"` trả về `None` vì không tìm thấy `"a"` trong `DIGITS`, rồi tầng `"3a5"` truyền tiếp `None`.

## 4. Các bước của `parse_amount`
1. Kiểm tra đầu vào có phải chuỗi không; nếu không thì trả về `None`.
2. Dùng `strip()` bỏ khoảng trắng ở hai đầu.
3. Nếu chuỗi kết thúc bằng `đ`, bỏ ký tự đó rồi dùng `strip()` lần nữa để xử lý dạng `"20.000 đ"`.
4. Nếu chuỗi sau chuẩn hóa rỗng thì trả về `None`.
5. Nếu không có dấu chấm, gọi `digits_value` để kiểm tra và đọc toàn bộ chuỗi.
6. Nếu có dấu chấm, tách chuỗi thành các nhóm. Nhóm đầu phải dài từ một đến ba ký tự; mỗi nhóm sau phải dài đúng ba ký tự; không nhóm nào được rỗng.
7. Kiểm tra từng nhóm chỉ chứa chữ số bằng `digits_value`. Nếu nhóm nào sai thì trả về `None`.
8. Ghép các nhóm lại và gọi `digits_value` để lấy số nguyên.

Cần chuẩn hóa khoảng trắng và chữ `đ` trước khi kiểm tra nhóm; nếu không, đầu vào hợp lệ như `" 20.000 đ "` có thể bị xem là chứa ký tự lạ hoặc nhóm sai. Cần kiểm tra cấu trúc nhóm trước khi ghép để từ chối các dạng như `"1.23.456"` và `"1234.567"`.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu
- Bỏ chữ số cuối: `"305"` thành `"30"`. Công thức là `value(digits) = value(digits[:-1]) * 10 + value(digits[-1])`. Cách này phù hợp trực tiếp với yêu cầu đề bài.
- Bỏ chữ số đầu: `"305"` thành `"05"`. Chỉ cộng `value("05") + 3` là không đủ; cần biết độ dài chuỗi còn lại để xác định hàng của chữ số đầu. Công thức là `value(digits) = first_digit * 10 ** (len(digits) - 1) + value(digits[1:])`.

## 6. Bộ dữ liệu thử

Các kết quả mong đợi dưới đây được tính tay trước khi chạy. Kết quả chạy thật được đối chiếu bằng `doc_so_tien.py` và `kiem_tra.py`.

- Đầu vào `"50000"`: mong đợi `50000`; chạy thật `50000`.
- Đầu vào `"1.234.567đ"`: mong đợi `1234567`; chạy thật `1234567`.
- Đầu vào `" 20.000 đ "`: mong đợi `20000`; chạy thật `20000`.
- Đầu vào `"1.23.456"`: mong đợi `None`; chạy thật `None`.
- Đầu vào `"12a"`: mong đợi `None`; chạy thật `None`.
- Đầu vào `""`: mong đợi `None`; chạy thật `None`.
- Đầu vào `"0"`: mong đợi `0`; chạy thật `0`.
- Đầu vào `["120.000đ", "85.500", "abc", "1.000.000đ"]`: mong đợi `(1205500, 1)`; chạy thật `(1205500, 1)`.
- Đầu vào `[]`: mong đợi `(0, 0)`; chạy thật `(0, 0)`.

## 7. Độ phức tạp

Gọi `d` là số chữ số tối đa của một số tiền và `n` là số dòng.

- `digits_value` có `d` tầng đệ quy. Mỗi lần dùng `digits[:-1]` tạo một chuỗi con; tổng số ký tự được sao chép là `d + (d - 1) + ... + 1`. Vì vậy thời gian là `O(d²)`. Nếu không tính chi phí tạo chuỗi con, phần tính toán số học là `O(d)`.
- `total_amounts` có `n` tầng đệ quy. Mỗi lần dùng `texts[1:]` tạo danh sách con, tổng số phần tử được sao chép là `n - 1 + n - 2 + ... + 1`, nên riêng chi phí này là `O(n²)`. Mỗi dòng còn gọi `parse_amount`; với tối đa `d` chữ số, việc kiểm tra/đọc chữ số có thời gian `O(d²)` do các lần cắt chuỗi trong `digits_value`. Tổng thời gian là `O(n² + n * d²)`. Nếu không tính chi phí sao chép danh sách (hoặc dùng chỉ số thay cho `texts[1:]`), phần xử lý các dòng là `O(n * d²)`.
