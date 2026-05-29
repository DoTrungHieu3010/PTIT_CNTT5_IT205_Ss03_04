invoice_quantity = int(input("Nhập số lượng hóa đơn trong ca: "))
max_invoice = 0
min_invoice = 0
for i in range(1,invoice_quantity + 1):
    invoice_value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    
    if max_invoice < invoice_value:
        max_invoice = invoice_value
    
    if min_invoice > invoice_value:
        min_invoice = invoice_value
    elif min_invoice == 0:
        min_invoice = invoice_value
        
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_invoice} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min_invoice} VND")