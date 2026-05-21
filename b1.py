# input: người dùng nhập số lượng chi nhánh và doanh thu của từng chi nhánh theo từng tháng
# output: hiển thị doanh thu của từng chi nhánh theo từng tháng

revenues = [
    [135, 160, 175],
    [95, 125, 140],
    [215, 225, 240]
]

for branch in range(len(revenues)):
    for month in range(len(revenues[branch])):
        revenue = revenues[branch][month]
        print(f"Chi nhánh {branch + 1}, tháng {month + 1}: {revenue} triệu đồng")
        
# Lỗi do truy cập sai thứ tự mảng 2 chiều từ [branch][month] thành [month][branch]
# Điều này làm dữ liệu doanh thu bị hiển thị sai chi nhánh và sai tháng