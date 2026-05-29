total = 0
count_day = 0
for day in range(1,8):
    revenue = int(input(f"Nhập doanh thu ngày {day}: "))
    total += revenue
    if count_day == 0:
        if total >= 5000000:
            count_day = day
    
avg_total = total // 7
information = f"""
--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---
Tổng doanh thu cả tuần: {total} VND
Doanh thu trung bình mỗi ngày: {avg_total} VND
Số ngày doanh thu đạt mục tiêu (>= 5,000,000 VND): {count_day} ngày 
"""

print(information)