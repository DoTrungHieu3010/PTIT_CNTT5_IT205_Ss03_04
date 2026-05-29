answer = 50
choice = False

for i in range(1,6):
    choice = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))
    if choice < answer:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn")
    elif choice > answer:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn")
    else:
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn")
        choice = True
        break;

if(choice == False):
    print("Bạn không đoán đúng mã số may mắn!")
print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
    