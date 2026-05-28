#Câu 1:
stock = int(input("Nhập số lượng tồn kho: "))
if stock < 0:
    print("Số lượng tồn kho không hợp lệ")
status = ""
if stock >= 50:
    status = "Hàng đầy kho"
elif stock >= 10:
    status = "Mức an toàn"
else: 
    status = "Sắp hết hàng, cần báo cáo nhập thêm"
print(status)

#Câu 2:
stock_fall = 0
sum_fall = 0
while True:
    stock_fall = int(input("Tổng số hàng lỗi (nhập -1 để thoát chương trình): "))
    if stock_fall == -1:
        break
    if stock_fall < 0:
        print("Số lượng hàng lỗi không hợp lệ")
        continue
    sum_fall += stock_fall
print("Tổng số hàng lỗi:", sum_fall)

#Câu 3:
ton_kho = 100
while True:
    xuat_kho = int(input("Nhập số lượng xuất kho: "))
    if xuat_kho < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
        continue
    if xuat_kho > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue
    ton_kho -= xuat_kho
    print("Xuất kho thành công!")
    print("Tồn kho còn lại:", ton_kho)
    break