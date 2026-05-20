list_bill = []
bill = int(input("Nhập số lượng hoa đơn trong ca: "))
for i in range(bill) :
    bill_order = int(input(f'Nhập giá trị hóa đơn thứ {i+1}: '))
    list_bill.append(bill_order)

max_bill = max(list_bill)
min_bill = min(list_bill)

print("---KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f'Hóa đơn có giá trị cao nhất: {max_bill} VND')
print(f'Hóa đơn có giá trị thấp nhất: {min_bill} VND')