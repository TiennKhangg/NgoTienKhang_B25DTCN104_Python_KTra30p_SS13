staff_list = [
    {
        "ID": 100,
        "Name": "Khang",
        "Salary": 13000
    }
]
id = 101

while True:
    print("\nQuản lý nhân sự")
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Tìm kiếm nhân viên (Theo mã)")
    print("4. Xóa nhân viên khỏi hệ thống")
    print("5. Thoát chương trình")
    choice = input("Nhập lựa chọn: ")
    match choice:
        case "1":
            name = input("Nhập họ tên nhân viên: ").strip()
            if name == "":
                print("Tên không được để trống!")
                continue
            try:
                salary = int(input("Nhập mức lương: "))
            except ValueError:
                print("Lương phải là số!")
                continue
            if salary < 0:
                print("Lương phải là số dương!")
                continue
            staff_list.append({
                "ID": id,
                "Name": name,
                "Salary": salary
            })
            print(f"Thêm nhân viên thành công ID: {id}")
            id += 1
        case "2":
            if len(staff_list) == 0:
                print("Chưa có dữ liệu nhân sự!")
                continue

            print(f"{'ID':<10}{'Tên nhân viên':<25}{'Mức lương'}")

            for item in staff_list:
                print(
                    f"{item['ID']:<10}"
                    f"{item['Name']:<25}"
                    f"{item['Salary']}"
                )

        case "3":
            search = input("Nhập ID nhân viên cần tìm: ")
            found = False
            for item in staff_list:
                if search == str(item["ID"]):
                    print(f"ID: {item['ID']} Tên: {item['Name']} Lương : {item['Salary']}")
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy nhân viên có ID {search}")

        case "4":
            search = input("Nhập ID nhân viên muốn xóa: ")
            found = False
            for i, item in enumerate(staff_list):
                if search == str(item["ID"]):
                    staff_list.pop(i)
                    print("Xóa thành công!")
                    found = True
                    break
            if not found:
                print("Không tìm thấy nhân viên để xóa!")

        case "5":
            print("Đang thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ!")