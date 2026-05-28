# Input:

# n: số phòng học (số nguyên dương)
# Với mỗi phòng:
# r: số hàng ghế (số nguyên dương)
# c: số ghế trên mỗi hàng (số nguyên dương)
# Output:

# In hình chữ nhật dấu * kích thước r x c cho mỗi phòng
# Nếu r hoặc c > 10, in thông báo dừng nhập
# Kiểm tra hợp lệ dữ liệu, yêu cầu nhập lại nếu sai
# Giải pháp gọn
# Dùng vòng lặp nhập n và từng phòng
# Kiểm tra dữ liệu hợp lệ
# In hình chữ nhật hoặc dừng khi r hoặc c > 10
# Pseudocode
# Nhập n
# Nếu n <= 0: in lỗi, dừng
# Với i từ 1 đến n:
#     Nhập r, c (kiểm tra hợp lệ)
#     Nếu r > 10 hoặc c > 10: in thông báo, dừng
#     In r hàng, mỗi hàng c dấu '*'


n = int(input("Nhap so phong hoc: "))
i = 1
while i <= n:
    r = input(f"Nhap so hang ghe cho phong {i}: ")
    while not (r.isdigit() and int(r) > 0):
        print("Nhap sai, nhap lai.")
        r = input(f"Nhap so hang ghe cho phong {i}: ")
    r = int(r)
    
    c = input(f"Nhap so ghe tren moi hang cho phong {i}: ")
    while not (c.isdigit() and int(c) > 0):
        print("Nhap sai, nhap lai.")
        c = input(f"Nhap so ghe tren moi hang cho phong {i}: ")
    c = int(c)
    
    if r > 10 or c > 10:
        print("10")
        print("Phong qua lon. Dung nhap du lieu")
        break
    
    for _ in range(r):
        print("*" * c)
    i += 1
