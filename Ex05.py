total = 0
count = 0
big_invoice = 0
percent = 0
i = 0
while True:
    invoice_value = int(input(f"Khách hàng {i+1} - Nhập giá trị hóa đơn: "))
    choice = input("Có muốn nhập tiếp không? (C/K): ")
    if choice == "K":
        total += invoice_value
        count += 1
        if invoice_value >= 1000000:
            big_invoice += 1
        i += 1
        break
    elif choice == "C":
        total += invoice_value
        count += 1
        if invoice_value >= 1000000:
            big_invoice += 1
        i += 1
    else:
        print("Giá trị nhập vào không hợp lệ!")
        break
    
percent = big_invoice / count * 100
infor = f"""
--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---
Tổng số hóa đơn đã xử lý: {count} hóa đơn.
Tổng doanh thu cuối ngày: {total} VND.
Số hóa đơn lớn (>= 1,000,000 VND): {big_invoice} hóa đơn.
Tỷ lệ hóa đơn lớn đạt: {percent:.1f}% trên tổng số đơn hàng.
"""

print(infor)
    
    