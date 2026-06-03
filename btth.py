grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh    | Điểm Toán | Điểm Anh | ĐTB ")
    print("------------------------------------------------------------")
    for index in range(len(book)):
        print(f"{book[index]["id"]:<6}|{book[index]["name"]:<17}|{book[index]["info"][0]:<11}|{book[index]["info"][1]:<11}|{(book[index]["info"][0] + book[index]["info"][1]) / 2:<11}")
    print("------------------------------------------------------------")

def add_student(book):
    while True:
        new_id = input("Nhập mã học sinh mới: ")
        flag = False
        for index in range(len(book)):
            if new_id == book[index]["id"]:
                print(f"Lỗi: Mã học sinh {new_id} đã tồn tại! Vui lòng nhập mã khác.")
                flag = True
        if flag == True:
            continue
        new_name = input("Nhập tên học sinh: ")
        new_poin_ta = float(input("Nhập điểm Anh: "))
        new_poin_to = float(input("Nhập điểm Toán: "))

        book.append({"id": new_id, "name": new_name, "info": (new_poin_to, new_poin_ta)})
        print(f"Thành công: Đã thêm học sinh {new_id} vào hệ thống!")
        break

def update_scores(book):
    while True:
        new_id = input("Nhập mã học sinh cần cập nhật: ")
        new_poin_ta = float(input("Nhập điểm Anh: "))
        new_poin_to = float(input("Nhập điểm Toán: "))
        flag = None
        for index in range(len(book)):
            if new_id == book[index]["id"]:
                flag = book[index]
        if flag is None:
            print("Mã không tồn tại")
            continue
        else:
            new_poin_ta = float(input("Nhập điểm Anh: "))
            new_poin_to = float(input("Nhập điểm Toán: "))
            flag["info"] = (new_poin_to,new_poin_ta)
            break

def delete_student(book):
    while True:
        new_id = input("Nhập mã học sinh mới: ")
        flag = None
        for index in range(len(book)):
            if new_id == book[index]["id"]:
                flag = index
        if flag is None:
            print("Mã không tồn tại")
            continue
        else:
            book.pop(flag)
            print(f"Thành công: Đã xóa hồ sơ học sinh {new_id} khỏi hệ thống!")
            break
    
if __name__ == "__main__":
    while True:
        choice = int(input("""
        === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
        1. Xem bảng điểm học sinh
        2. Thêm hồ sơ học sinh mới
        3. Cập nhật điểm số
        4. Xóa hồ sơ học sinh
        5. Thoát chương trình
        ================================
        Chọn chức năng (1-5): """))

        match choice:
            case 1:
                display_grades(grade_book)
            case 2:
                add_student(grade_book)
            case 3:
                update_scores(grade_book)
            case 4:
                delete_student(grade_book)
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            case _:
                print("Vui lòng nhập lại (1-5)")

