
# PHÂN TÍCH VÀ THIẾT KẾ: NHẬP LÔ MÃ ĐƠN AHAMOVE

## 1. Input / Output
### Chức năng 1: Xem các mã đã nhập
- Input: Danh sách mã đơn trong hệ thống.
- Output: In số thứ tự và mã đơn của từng phần tử, cuối cùng in tổng số mã.
- Trường hợp bình thường: Có 5 mã thì in đủ 5 mã và `Có 5 mã`.
- Trường hợp kho rỗng: In `Có 0 mã`.

### Chức năng 2: Kiểm tra lô
- Input: Chuỗi mã đơn, các mã cách nhau bởi dấu phẩy.
- Output: Thông báo không có mã lặp hoặc vị trí mã lặp đầu tiên.
- Ví dụ: `AH000201, AH000202, ah000201`.
- Kết quả: `Lô 3 mã: mã thứ 3 lặp lại mã thứ 1 (AH000201)`.
- Nếu không có mã lặp: In `Lô 2 mã: không có mã lặp`.
- Nếu mã không hợp lệ: Báo `Mã đơn không hợp lệ: <mã>`.
- Nếu lô rỗng: Báo `Lô không có mã nào`.
- Nếu có nhiều mã lặp: Chỉ thông báo lần lặp đầu tiên.

### Chức năng 3: Nhập lô
- Input: Chuỗi mã đơn cách nhau bởi dấu phẩy.
- Output: Số mã được thêm, số mã bị bỏ và danh sách mã bị bỏ theo thứ tự gặp.
- Mã mới được thêm vào cuối danh sách.
- Mã đã có trong hệ thống hoặc đã xuất hiện trước đó trong lô sẽ bị bỏ.
- Nếu lô rỗng: Báo `Lô không có mã nào`.
- Nếu có một mã sai định dạng: Báo lỗi và không nhập bất kỳ mã nào của lô.

### Chức năng 4: Tra một mã
- Input: Một mã đơn.
- Output: Vị trí mã trong hệ thống hoặc thông báo chưa có mã.
- Ví dụ: `Mã AH000202 ở vị trí 7`.
- Nếu chưa có: `Chưa có mã AH000999`.
- Nếu mã sai định dạng: Báo lỗi mã đơn không hợp lệ.

### Chức năng 5: Thoát
- Input: Lựa chọn 5.
- Output: In tổng số mã trong hệ thống và thông báo tạm biệt.

---

## 2. Luồng chương trình
1. Khởi tạo danh sách stock bằng make_stock().
2. Tạo set known từ stock để lưu các mã đã có.
3. Tạo dict positions để lưu mã và vị trí của mã.
4. Hiển thị menu và nhận lựa chọn.
5. Nếu chọn 1: In danh sách mã và số lượng.
6. Nếu chọn 2: Nhập lô, chuẩn hóa mã, gọi first_duplicate() và in kết quả.
7. Nếu chọn 3: Nhập lô, kiểm tra toàn bộ dữ liệu, gọi import_batch(), cập nhật positions.
8. Nếu chọn 4: Nhập mã, gọi position_of() để tra vị trí.
9. Nếu chọn 5: In số lượng mã và kết thúc.
10. Nếu lựa chọn không hợp lệ: In thông báo lỗi và quay lại menu.

---

## 3. Các bước, lưu đồ của first_duplicate
### Các bước thực hiện
- B1: Tạo từ điển seen rỗng để lưu mã và vị trí xuất hiện đầu tiên.
- B2: Duyệt từng mã trong danh sách codes, vị trí bắt đầu từ 1.
- B3: Kiểm tra mã hiện tại có trong seen hay chưa.
- B4: Nếu đã có, trả về vị trí xuất hiện đầu tiên và vị trí hiện tại.
- B5: Nếu chưa có, lưu mã và vị trí hiện tại vào seen.
- B6: Nếu duyệt hết danh sách mà không gặp mã trùng, trả về None.

### Lưu đồ
```text
             Bắt đầu
                 |
          Tạo từ điển seen
                 |
          Duyệt từng mã
                 |
          Mã có trong seen?
             /       \
           Có         Không
           |             |
     Trả vị trí      Lưu mã và
     lần đầu và     vị trí vào seen
     vị trí lặp          |
           |        Còn mã không?
        Kết thúc      /       \
                    Có        Không
                    |           |
               Duyệt tiếp   Trả về None
                                |
                             Kết thúc
```

### Bảng chạy tay
Lô mã:
`AH000201, AH000202, AH000203, AH000202, AH000201`
| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | AH000201 | Chưa | {AH000201: 1} |
| 2 | AH000202 | Chưa | {AH000201: 1, AH000202: 2} |
| 3 | AH000203 | Chưa | {AH000201: 1, AH000202: 2, AH000203: 3} |
| 4 | AH000202 | Rồi, ở vị trí 2 | Dừng, trả về (2, 4) |
Kết quả:
`Mã thứ 4 lặp lại mã thứ 2 (AH000202)`.
Thuật toán dừng ngay khi gặp lần lặp đầu tiên nên không xét đến mã thứ 5.

---

## 4. Ba cấu trúc dữ liệu song song
Chương trình sử dụng ba cấu trúc dữ liệu:
### List stock
- Lưu toàn bộ mã đơn theo thứ tự nhập.
- Dùng để hiển thị danh sách và xác định số lượng mã.
- Khi có mã mới thì thêm vào cuối list.
### Set known
- Lưu các mã đã có trong hệ thống.
- Dùng để kiểm tra mã có bị trùng hay không.
- Khi thêm mã mới vào stock thì phải thêm mã đó vào known.
- Set giúp kiểm tra mã tồn tại nhanh, trung bình O(1).
### Dictionary positions
- Lưu cặp mã đơn và vị trí của mã trong stock.
- Dùng để tra vị trí một mã mà không cần duyệt list.
- Khi thêm mã mới vào stock thì phải cập nhật vị trí tương ứng trong positions.
- Vị trí bắt đầu từ 1.
### Vì sao phải cập nhật cả ba?
Ba cấu trúc có nhiệm vụ khác nhau nhưng cùng quản lý một hệ thống mã đơn.
Khi thêm một mã mới:
- Thêm mã vào stock để lưu thứ tự.
- Thêm mã vào known để kiểm tra trùng.
- Thêm mã và vị trí vào positions để tra cứu.
Nếu chỉ cập nhật một hoặc hai cấu trúc, dữ liệu giữa chúng sẽ không đồng nhất.

---

## 5. Số phép so và Big-O
### Số phép so của cách cũ
Cách cũ so từng mã với tất cả mã đứng trước.
Với n mã không trùng, số phép so là:
n * (n - 1) / 2
Với 200.000 mã:
200.000 * 199.999 / 2 = 19.999.900.000 phép so.

### So sánh cách cũ và cách mới
**Kiểm tra lô:**
- Cách cũ: O(n²), do phải so từng mã với các mã đứng trước.
- Cách mới: O(n) trung bình, dùng set hoặc dict để kiểm tra mã đã xuất hiện chưa.
- Bộ nhớ phụ cách mới: O(n).
**Nhập lô:**
- Cách cũ: O(n²) trong trường hợp phải tra list để kiểm tra mã trùng.
- Cách mới: O(n) trung bình, dùng set known để kiểm tra mã.
- Bộ nhớ phụ: O(n) cho danh sách mã bị bỏ và cấu trúc lưu mã đã biết.
**Tra một mã:**
- Cách cũ: O(n), phải duyệt list để tìm mã.
- Cách mới: O(1) trung bình, dùng dict positions.
- Bộ nhớ phụ của từ điển positions: O(n).

### Kết luận
Sử dụng bảng băm giúp chương trình xử lý lô mã lớn nhanh hơn. Việc dùng list, set và dict song song giúp vừa giữ đúng thứ tự mã, vừa kiểm tra trùng và tra vị trí hiệu quả.
