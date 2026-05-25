age = int(input("Nhập tuổi của bạn: "))
if age < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (không được phép âm)")
    exit() 

systolicBloodPressure = int(input("Nhập số huyết áp tâm thu: "))
if systolicBloodPressure < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (không được phép âm)")
    exit()

bloodSugar = int(input("Nhập số đường huyết: "))
if bloodSugar < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (không được phép âm)")
    exit()

if age >= 75:
    print("TỪ CHỐI PHẪU THUẬT: Bệnh nhân quá độ tuổi an toàn (>= 75 tuổi)")

elif not (90 <= systolicBloodPressure <= 140):
    print("TỪ CHỐI PHẪU THUẬT: Bệnh nhân có huyết áp tâm thu vượt quá mức cho phép")

elif bloodSugar >= 150:
    print("TỪ CHỐI PHẪU THUẬT: Bệnh nhân có lượng đường trong máu vượt mức cho phép")

else:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")