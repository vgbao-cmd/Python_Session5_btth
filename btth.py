
qty_employee = int(input("Nhập số lượng nhân viên:")) 

while True: 
    for i in range (qty_employee): 
        name_employee = input("Nhập tên nhân viên:")
        qty_work_date = int(input("Nhập số lượng ngày làm:"))

        if(qty_employee <0 or qty_employee >22): 
            print("Dữ liệu không hợp lệ!!!")
            continue

        

        print(f"{name_employee}")
        if(qty_work_date == 0): 
            print("nhân viên nghỉ toàn bộ tháng ")
            continue
        for i in range(qty_work_date):
            print("*",end="")
        print()
        if(qty_work_date > 18): 
            print("làm việc chăm chỉ!")
        elif(qty_work_date<10): 
            print("Làm việc ít")
        else: 
            print("Làm việc bình thường")

    break
        