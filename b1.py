# 1. Lỗi truyền sai thứ tự tham số:
# price, discount, shipping_fee nhưng người dùng có thể truyền sai vị trí
# → dẫn đến tính sai công thức
# 2. Lỗi công thức:
# Nếu discount bị truyền nhầm thành số tiền (vd 15000)
# thì phép tính: price * discount sẽ sai hoàn toàn
# 3. Lỗi None (nếu hàm không return):
# Nếu không có return total → order_total = None
# → khi cộng thêm sẽ gây lỗi TypeError
# 4. print() chỉ hiển thị kết quả, không dùng để xử lý tiếp
# return mới dùng để lưu giá trị cho bước sau
# Hàm tính giá cuối cùng của đơn hàng

def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total
order_total = calculate_final_price(100000, 0.1, 15000)
final_payment = order_total + 5000
print("Khách hàng cần thanh toán:", final_payment)