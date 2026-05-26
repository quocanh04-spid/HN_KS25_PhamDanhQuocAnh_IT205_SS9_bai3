order_list = ["GE001", "GE002", "GE003"]
while True :
    print("|========== Hệ thống quản lí đơn hàng ==========|")
    print("|     1 hiển thị danh sách đơn hàng             |")
    print("|     2 thêm đơn hàng mới                       |")
    print("|     3 xoá đơn hàng theo mã                    |")
    print("|     4 thoát chương trình                      |")
    print("|===============================================|")
    choice = input("vui lòng chọn từ 1 - 4    :")
    match choice :
        case "1" :
            print("danh sách đơn hàng hiện tại")
            print(order_list)
        case "2" :
            id = input("nhập mã đơn hàng mới :     ")
            new_id = id.strip().upper()
            order_list.append(id)
        case "3" :
            xoa = input("nhập vào mã đơn hàng cần xoá :       ")
            new_xoa = xoa.strip().upper()
            if new_xoa in order_list :
                order_list.remove(new_xoa)
                print("đã xoá đơn" , new_xoa)
            else :
                print("không tìm thấy đơn hàng")
        case "4" :
            print("thoát chương trình")
            break

