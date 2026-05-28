# Sau khi chạy dòng lệnh delivery_orders.insert(0, "GE000"), danh sách delivery_orders thay đổi như thế nào?
# Phần tử "GE000" được chèn vào vị trí đầu tiên (index 0). Tất cả các phần tử đang có sẵn 
# trong danh sách sẽ bị đẩy lùi về phía sau (sang phải) 1 vị trí.
# Danh sách lúc này trở thành: ['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004'].
# Vì sao dòng sau sửa sai đơn hàng cần cập nhật? delivery_orders[1] = "GE002-UPDATED"
# Vì sau khi chèn "GE000" vào vị trí 0, phần tử tại index 1 lúc này là "GE001" (chứ không phải "GE002" như ban đầu). Câu lệnh này đã vô tình ghi đè 
# và làm hỏng mã đơn hàng "GE001".
# Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index nào?
# Ban đầu "GE002" nằm ở index 1. Sau khi bị đẩy lùi 1 vị trí, nó hiện đang nằm ở index 2.
# Vì sao dòng delivery_orders.remove(3) gây lỗi? Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?
# Phương thức remove() hoạt động bằng cách tìm và xóa phần tử theo giá trị (value), không phải theo vị trí (index).
# Chương trình gây lỗi ValueError: list.remove(x): x not in list vì nó đang cố tìm một phần tử có giá trị là số nguyên 3 trong danh sách để xóa,
# nhưng danh sách của chúng ta chỉ chứa toàn chuỗi (string).
# Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?
# Lệnh đúng là truyền trực tiếp giá trị cần xóa vào: delivery_orders.remove("GE003-CANCEL")
# Phương thức pop() có tác dụng gì?
# Phương thức pop() dùng để xóa một phần tử tại vị trí chỉ định (mặc định là phần tử cuối cùng nếu không truyền index) ra khỏi List, 
# đồng thời trả về (return) chính phần tử vừa bị xóa đó.
# Vì sao chương trình báo lỗi khi in biến transferred_order? Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh như thế nào?
# Chương trình báo lỗi vì lập trình viên mới chỉ gọi delivery_orders.pop() để xóa phần tử cuối, nhưng lại quên không gán giá trị trả về của 
# nó vào biến transferred_order. Do đó, khi lệnh print gọi đến biến này, Python sẽ báo lỗi NameError vì biến chưa được khởi tạo.
# Lệnh viết đúng cần có phép gán: transferred_order = delivery_orders.pop()

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print(f"Danh sách đơn hàng còn lại: {delivery_orders}")
print(f"Đơn hàng được bàn giao: {transferred_order}")