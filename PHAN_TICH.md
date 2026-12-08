# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

| Hàm             | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                     | Trả về trong các bẫy                                                                                                                                        |
| --------------- | ---------------------- | ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `digits_value`  | digits: str            | int, ví dụ "2024" -> 2024, "007" -> 7 | "" -> None; "12a" -> None                                                                                                                                   |
| `parse_amount`  | text: str              | int, ví dụ " 20.000 đ " -> 20000      | Bẫy 1: "đ" -> None. Bẫy 2: "1.23.456", "1234.567", ".500", "1.000.", "1..000" -> None. Bẫy 3: "12a", "-5.000", "5,000" -> None. Bẫy 4: "" -> None, "0" -> 0 |
| `total_amounts` | texts: list[str]       | tuple (tổng, số dòng sai)             | Bẫy 5: ["120.000đ", "85.500", "abc", "1.000.000đ"] -> (1205500, 1); [] -> (0, 0)                                                                            |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi       | digits_value                                                                        | total_amounts                                                                         |
| ------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| Cơ sở         | "" -> None; một ký tự -> vị trí trong DIGITS (None nếu lạ)                          | texts rỗng -> (0, 0)                                                                  |
| Phần ghép     | giá trị(bỏ chữ số cuối) x 10 + giá trị(chữ số cuối); một trong hai là None thì None | kết quả của texts[1:], rồi cộng số của dòng đầu (hợp lệ) hoặc tăng số dòng sai thêm 1 |
| Tiến về cơ sở | mỗi lần bỏ 1 ký tự cuối, dài d giảm dần về 1                                        | mỗi lần bỏ 1 dòng đầu, n giảm dần về 0                                                |

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào

| Lời gọi | Chuỗi | Trả về khi quay lên |
| ------- | ----- | ------------------- |
| 1       | "305" | 30 x 10 + 5 = 305   |
| 2       | "30"  | 3 x 10 + 0 = 30     |
| 3       | "3"   | 3 (cơ sở)           |

Ký tự lạ, ví dụ "3a5": lời gọi "3a" có phần đầu = 3, chữ số cuối "a" cho None, nên
trả None. Tầng "3a5" nhận head_value = None nên trả None luôn, không tính phép nhân.
Mỗi tầng kiểm tra None trước khi tính, nên None đi thẳng lên tầng trên cùng.

## 4. Các bước của parse_amount

1. strip hai đầu.
2. Nếu cuối là "đ" thì bỏ "đ", rồi rstrip khoảng trắng trước nó.
3. Chuỗi rỗng thì trả None.
4. split(".") thành các nhóm; không có dấu chấm thì đọc thẳng.
5. Kiểm tra từng nhóm: độ dài (đầu 1-3, sau đúng 3) và toàn chữ số.
6. Ghép các nhóm lại và đọc bằng digits_value.

strip phải trước bỏ "đ" vì dấu cách cuối che mất chữ đ; bỏ "đ"
trước khi kiểm tra nhóm vì "đ" không phải chữ số; kiểm tra nhóm TRƯỚC khi ghép
vì sau khi ghép "1.23.456" thành "123456" thì trông hợp lệ, không còn dấu vết sai.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

Bỏ chữ số cuối: công thức trực tiếp, chỉ cần kết quả nhỏ hơn: value = value(phần đầu) x 10 + chữ số cuối.
Bỏ chữ số đầu: value = chữ số đầu x 10^(độ dài - 1) + value(phần còn lại), nên phải
biết thêm độ dài (lũy thừa của 10) ở mỗi tầng, hoặc truyền thêm giá trị tích lũy
qua tham số phụ (đổi chữ ký hàm). Cách bỏ chữ số cuối đơn giản hơn.

## 6. Độ phức tạp

| Hàm             | Thời gian                                                               | Ghi chú                                                                                                              |
| --------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `digits_value`  | O(d) lời gọi (mỗi lời gọi cắt lát nên tính cả sao chép là O(d²), d nhỏ) | stack O(d)                                                                                                           |
| `parse_amount`  | O(d)                                                                    | duyệt các nhóm và đọc số                                                                                             |
| `total_amounts` | O(n x d)                                                                | n lời gọi, mỗi dòng đọc O(d); cắt texts[1:] thêm O(n²) phần tử sao chép, không đáng kể với vài chục dòng; stack O(n) |
