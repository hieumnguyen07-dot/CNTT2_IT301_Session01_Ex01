# Phân tích lỗi: tra cứu đơn hàng theo mã

## 1. Các giá trị của i với danh sách 4 đơn; đơn không bao giờ được xét
Với today có 4 phần tử (len(orders) = 4), điều kiện dừng là i < 3. Biến i chỉ chạy qua các giá trị 0, 1, 2.
Đơn không bao giờ được xét: Phần tử ở chỉ số 3, tức đơn cuối cùng {"code": "DH1004", "status": "Đang giao"}.

## 2. Bảng chạy tay lần tra DH0903

| Lượt | i | checked | Đơn đang xét | Ghi chú |
|---|---|---|---|---|
| 1 | 0 | 1 | {"code": "DH0901", "status": "Đã giao"} | Mã không khớp DH0903, tăng i lên 1 |
| 2 | 1 | 1 | {"code": "DH0902", "status": "Đã hủy"} | Trạng thái "Đã hủy", gặp continue nên nhảy lên đầu vòng lặp, không tăng checked hay i |
| 3 | 1 | 1 | {"code": "DH0902", "status": "Đã hủy"} | Vẫn ở i = 1, trạng thái "Đã hủy" nên lại gặp continue (i giữ nguyên là 1) |


Vì sao vòng lặp không dừng:
Từ lượt 2 trở đi, orders[1] có trạng thái "Đã hủy" khiến lệnh continue chạy lặp lại liên tục, bỏ qua i += 1. Biến i luôn bằng 1 nên điều kiện 1 < 2 mãi đúng và vòng lặp chạy vô hạn.

## 3. Dòng lệnh bỏ qua i += 1 và cách viết lại thân vòng lặp
Dòng lệnh làm bỏ qua 'i +=1' là 'continue' bên trong nhánh 'if orders[i]["status"] == "Đã hủy":'.

while i < len(orders):
    checked += 1
    current = orders[i]
    i += 1
    if current["status"] == "Đã hủy":
        continue
    if current["code"] == code:
        return i - 1, checked

## 4. Đơn đã hủy có được cộng vào checked không
Trong mã cũ, lệnh continue chạy trước checked += 1, nên các đơn có trạng thái "Đã hủy" bị bỏ qua và không được tính vào checked.

## 5. Tra mã DH0902 phải trả về gì
Phải trả về (None, 3).

## 6. Số đơn đã xét trong trường hợp tốt nhất và xấu nhất
Trường hợp tốt nhất: 1 đơn (gặp đúng đơn hợp lệ khớp mã ngay ở vị trí đầu tiên i = 0).

Trường hợp xấu nhất: n đơn (xảy ra khi mã cần tìm ở vị trí cuối cùng n - 1, hoặc mã không có trong danh sách / chỉ có ở đơn "Đã hủy" nên phải duyệt hết toàn bộ n đơn).

## 7. Ba bộ dữ liệu thử

| Bộ | Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| Mã có | orders = [{"code": "DH1001", "status": "Đang giao"}, {"code": "DH1004", "status": "Đang giao"}], code = "DH1004" | (1, 2) | (1, 2) |
| Mã không có | orders = [{"code": "DH0902", "status": "Đã hủy"}, {"code": "DH1001", "status": "Đang giao"}], code = "DH0902" | (None, 2) | (None, 2) |
| Danh sách rỗng | orders = [], code = "DH1001" | (None, 0) | (None, 0) |
