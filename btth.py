input_number_nv = int(input("Nhap so luong nhan vien: "))
for i in range(1, input_number_nv + 1):
    input_name_nv = input(f"\nNhap ten nhan vien thu {i}: ")
    input_day = int(input("Nhap so ngay lam: "))

    if input_day < 0 or input_day > 22:
        print("Du lieu khong hop le")
        continue
    elif input_day == 0:
        print("Nhan vien nghi toan bo thang")
    else:
        print(f"{input_name_nv}: ","*" * input_day)
        if input_day >= 18:
            print("Lam viec cham chi")
        elif input_day < 10:
            print("Lam viec it")
        else:
            print("Lam viec binh thuong")