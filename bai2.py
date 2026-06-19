students = [[0]*3 for _ in range(3)]

for branch in range(3):
    print(f"Nhập số học viên cho Chi nhánh {branch+1}:")
    for i in range(3):
        students[branch][i] = int(input(f"  Lớp {i+1}: "))

print("-------------- Kết quả --------------")
for branch in range(3):
    total = 0
    for i in range(3):
        total += students[branch][i]
    print(f"Chi nhánh {branch+1}: {total} học viên")