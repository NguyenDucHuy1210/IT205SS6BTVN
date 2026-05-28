qty_laptop = 0 
qty_phone = 0
qty_tablet = 0

while True:
    print("\n--- HỆ THỐNG QUẢN LÍ  KHO ---")
    print("1.xem báo cáo tồn kho")
    print("2.nhập kho")
    print("3.xuất kho")
    print("4.cảnh báo tồn kho thấp")
    print("5.thoát chương trình")

    choice = int(input("vui lòng nhập chức năng (1-5): "))

    if choice == 1:
        print("\n--- BÁO CÁO TỒN KHO HIỆN TẠI ---")

        print(f"Laptop ({qty_laptop}): ", end="")
        for _ in range(qty_laptop):
            print("*", end="")
        print()

        print(f"phone ({qty_phone}): ", end="")
        for _ in range(qty_phone):
            print("*", end="")
        print()

        print(f"Tablet ({qty_tablet}): ", end="")
        for _ in range(qty_tablet):
            print("*", end="")
        print()

    elif choice == 2:
        print("\n--- NHẬP KHO ---")
        print("1 - Laptop")
        print("2 - Điện thoại(phone)")
        print("3 - Máy tính bảng(tablet)")
        type_goods = int(input("chọn mặt hàng muốn nhập (1-3): "))
        if type_goods == 1 or type_goods == 2 or type_goods==3:
            while True:
                import_amount = int(input("nhập số lượng cần thêm: "))
                if import_amount < 0:
                    print("số lượng không hợp lệ, vui lòng nhập lại!")
            break

            if type_goods == 1:
                qty_laptop += import_amount

            if type_goods == 2:
                qty_phone += import_amount

            if type_goods == 3:
                qty_tablet += import_amount

        else:
            print("mặt hàng chọn không hợp lệ. Hủy thao tác")

    elif choice == 3:
        print("\n--- XUẤT KHO ---")
        print("1 - Laptop")
        print("2 - Điện thoại (Phone)")
        print("3 - Máy tính bảng (Tablet)")
        type_goods =  int(input("Chọn mặt hàng muốn xuất (1-3): "))
        
        if type_goods == 1 or type_goods == 2 or type_goods==3:

            while True:
                export_amount = int(input("Nhập số lượng cần xuất: "))
                if export_amount < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                    continue
                break
            
            if type_goods == 1:
                if export_amount > qty_laptop:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    qty_laptop -= export_amount
                    print("Xuất kho thành công!")
            elif type_goods == 2:
                if export_amount > qty_phone:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    qty_phone -= export_amount
                    print("Xuất kho thành công!")
            elif type_goods == 3:
                if export_amount > qty_tablet:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    qty_tablet -= export_amount
                    print("Xuất kho thành công!")
        else:
            print("Mặt hàng chọn không hợp lệ. Hủy thao tác!")

    elif choice == 4:
        print("\n--- CẢNH BÁO TỒN KHO THẤP (< 10) ---")
        report = False
        if qty_laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm).")
            report = True
        if qty_phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {qty_phone} sản phẩm).")
            report = True
        if qty_tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {qty_tablet} sản phẩm).")
            report = True
            
        if not report:
            print("Tất cả các mặt hàng đều có mức tồn kho an toàn (>= 10).")

    elif choice == 5:
        print("Đã thoát chương trình. Tạm biệt thủ kho!")
        break  

    else:
        print("Lựa chọn sai (Ví dụ: bạn nhập số không nằm trong khoảng 1-5). Vui lòng chọn lại!")
