# Câu 2: Mini project - Quản lý tồn kho cửa hàng công nghệ

laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:
    print("\n========== MENU QUẢN LÝ TỒN KHO ==========")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":
        print("\n----- BÁO CÁO TỒN KHO -----")
        print(f"Laptop ({laptop_stock}): ", end="")
        for i in range(laptop_stock):
            print("*", end="")
        print()

        print(f"Điện thoại ({phone_stock}): ", end="")
        for i in range(phone_stock):
            print("*", end="")
        print()

        print(f"Máy tính bảng ({tablet_stock}): ", end="")
        for i in range(tablet_stock):
            print("*", end="")
        print()

    elif choice == "2":
        print("\n----- NHẬP KHO -----")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product_choice = input("Bạn muốn nhập hàng nào? ")

        if product_choice == "1" or product_choice == "2" or product_choice == "3":
            while True:
                quantity = int(input("Nhập số lượng cần thêm: "))
                if quantity < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                else:
                    break

            if product_choice == "1":
                laptop_stock += quantity
                print("Nhập kho Laptop thành công!")
            elif product_choice == "2":
                phone_stock += quantity
                print("Nhập kho Phone thành công!")
            elif product_choice == "3":
                tablet_stock += quantity
                print("Nhập kho Tablet thành công!")
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")

    elif choice == "3":
        print("\n----- XUẤT KHO -----")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product_choice = input("Bạn muốn xuất hàng nào? ")

        if product_choice == "1" or product_choice == "2" or product_choice == "3":
            while True:
                quantity = int(input("Nhập số lượng cần xuất: "))
                if quantity < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                else:
                    break

            if product_choice == "1":
                if quantity > laptop_stock:
                    print("Không đủ hàng")
                else:
                    laptop_stock -= quantity
                    print("Xuất kho Laptop thành công!")
            elif product_choice == "2":
                if quantity > phone_stock:
                    print("Không đủ hàng")
                else:
                    phone_stock -= quantity
                    print("Xuất kho Phone thành công!")
            elif product_choice == "3":
                if quantity > tablet_stock:
                    print("Không đủ hàng")
                else:
                    tablet_stock -= quantity
                    print("Xuất kho Tablet thành công!")
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")

    elif choice == "4":
        print("\n----- CẢNH BÁO TỒN KHO THẤP -----")

        if laptop_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm)")

        if phone_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {phone_stock} sản phẩm)")

        if tablet_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {tablet_stock} sản phẩm)")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
