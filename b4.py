age = int(input("Nhập tuổi:"))
if age < 0 or age > 75:
    print("TỪ CHỐI PHẪU THUẬT. Tuổi không hợp lệ!")
else:
    blood_pressure = int(input("Hãy nhập huyết áp: "))
    if blood_pressure < 90 or blood_pressure > 140:
        print("TỪ CHỖI PHẪU THUẬT. Giá trị huyết áp không hợp lệ!")
    else:
        blood_sugar = int(input("Hãy nhập đường huyết: "))
        if blood_sugar > 150 or blood_sugar < 0:
            print("TỪ CHỐI PHẪU THUẬT. Đường huyết không hợp lệ!")
        else:
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")