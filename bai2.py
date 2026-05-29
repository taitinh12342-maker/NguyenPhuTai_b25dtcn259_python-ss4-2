Revenue_on_day = 0
total_revenue =0
count_high_revenue=0
for i in range(1,8):
    Revenue_on_day = int(input(f"Nhập doanh thu ngày {i}: "))
    total_revenue = total_revenue + Revenue_on_day
    if Revenue_on_day > 5_000_000:
        count_high_revenue + 1

print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
average_revenue = total_revenue / 7
print(f"Doanh thu trung bình mỗi ngày: {average_revenue}")
print(f"Số ngày đạt doanh thu mục tiêu(>= 5,000,000 VND): {count_high_revenue} ngày")