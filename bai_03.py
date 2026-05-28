order_list = ["GE001", "GE002", "GE003"]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    match choice :
        case "1" :
            if len(order_list) > 0 :
                print("\nDanh sách đơn hàng hiện tại:")
                for index, value in enumerate(order_list, start=1):
                    print(f"{index}. {value}")
                
            else:
                print("\nDanh sách đơn hàng hiện đang trống")

        case "2":
            order_new = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(order_new)

            print("\nDanh sách đơn hàng mới: ",order_list)

        case "3":
            order_remove = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            if order_remove in order_list:
                order_list.remove(order_remove)
                print("\nXóa đơn hàng thành công")
            else:
                print("\nKhông tìm thấy mã đơn hàng cần xóa")
        
        case "4":
            print("\nThoát chương trình")
            break

        case _ :
            print("\nLựa chọn không hợp lệ, vui lòng chọn lại")

