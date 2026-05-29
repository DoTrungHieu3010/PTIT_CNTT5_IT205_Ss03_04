add_money = int(input("Tổng tiền hóa đơn ban đầu: "))
total_discount = 0
total_pay = add_money

if add_money > 500000:
    total_discount = add_money *10 // 100
    total_pay = add_money - total_discount

information = f"""
--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---
Số tiền được giảm giá: {total_discount} VND
Tổng tiền khách phải trả: {total_pay} VND
"""

print(information)
    