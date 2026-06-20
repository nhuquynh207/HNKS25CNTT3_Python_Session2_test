from tabulate import tabulate

class Employee():
    def __init__(self, id, name, salary_day, work_days, allowance):
        self.id = id
        self.name = name
        self.salary_day = salary_day
        self.work_days = work_days
        self.allowance = allowance
        self.total_income = 0
        self.income_type = ''

        self.calculate_income()
        self.classify_income()

    def calculate_income(self):
        self.total_income = (self.work_days * self.salary_day) + self.allowance

    def classify_income(self):
        if self.total_income < 9000000:
            self.income_type = "Thấp"
        elif self.total_income < 15000000:
            self.income_type = "Trung bình"
        elif self.total_income < 30000000:
            self.income_type = "Khá"
        else:
            self.income_type = "Cao"


class EmployeeManager():
    def __init__(self):
        self.employees = [
            Employee("NV001", "Nguyễn Văn A", 100000, 20, 500000)
        ]

    def check_id(self, input_id):
        for idx, emp in enumerate(self.employees):
            if emp.id.strip().upper() == input_id.strip().upper():
                return idx
        return -1

    def add_employee(self):
        while True:
            id_emp = input("Nhập mã NV: ").strip().upper()
            if not id_emp:
                print("Mã NV không được rỗng!")
                continue
            if self.check_id(id_emp) != -1:
                print("Mã NV đã tồn tại!")
                continue
            break

        while True:
            name_emp = input("Nhập họ tên: ").strip().title()
            if not name_emp:
                print("Tên không được để trống!")
                continue
            break

        while True:
            salary_emp = input("Nhập lương ngày: ")
            if salary_emp.isdigit() and int(salary_emp) >= 0:
                salary_emp = int(salary_emp)
                break
            else:
                print("Lương ngày phải >= 0!")

        while True:
            input_allowance = input("Nhập phụ cấp: ")
            if input_allowance.isdigit() and int(input_allowance) >= 0:
                input_allowance = int(input_allowance)
                break
            else:
                print("Phụ cấp phải >= 0!")

        while True:
            total_day_work = input("Nhập số ngày công: ")
            if total_day_work.isdigit():
                total_day_work = int(total_day_work)

                if total_day_work < 0 or total_day_work > 31:
                    print("Ngày công phải từ 0 đến 31!")
                    continue
                break
            else:
                print("Ngày công không hợp lệ!")

        new_employee = Employee(
            id_emp,
            name_emp,
            salary_emp,
            total_day_work,
            input_allowance
        )

        self.employees.append(new_employee)
        print("Đã thêm thành công nhân viên có ID:", id_emp)

    def show_all(self):
        if not self.employees:
            print("Danh sách nhân viên trống!")
            return

        table = []

        for emp in self.employees:
            table.append([
                emp.id,
                emp.name,
                f"{emp.salary_day:,}",
                emp.work_days,
                f"{emp.allowance:,}",
                f"{emp.total_income:,}",
                emp.income_type
            ])

        header = [
            "ID",
            "HỌ TÊN",
            "LƯƠNG/NGÀY",
            "SỐ NGÀY CÔNG",
            "PHỤ CẤP",
            "TỔNG THU NHẬP",
            "LOẠI THU NHẬP"
        ]

        print(tabulate(table, headers=header, tablefmt="grid"))

    def update_employee(self):
        upd_id = input("Nhập mã NV cần cập nhật: ").strip().upper()

        index = self.check_id(upd_id)

        if index == -1:
            print(f"Mã NV {upd_id} không tồn tại!")
            return

        print("Đã tìm thấy mã NV", upd_id)

        while True:
            salary_emp = input("Nhập lương ngày: ")
            if salary_emp.isdigit() and int(salary_emp) >= 0:
                self.employees[index].salary_day = int(salary_emp)
                break
            else:
                print("Lương ngày phải >= 0!")

        while True:
            input_allowance = input("Nhập phụ cấp: ")
            if input_allowance.isdigit() and int(input_allowance) >= 0:
                self.employees[index].allowance = int(input_allowance)
                break
            else:
                print("Phụ cấp phải >= 0!")

        while True:
            total_day_work = input("Nhập số ngày công: ")

            if total_day_work.isdigit():
                total_day_work = int(total_day_work)

                if total_day_work < 0 or total_day_work > 31:
                    print("Ngày công phải từ 0 đến 31!")
                    continue

                self.employees[index].work_days = total_day_work
                break
            else:
                print("Ngày công không hợp lệ!")

        self.employees[index].calculate_income()
        self.employees[index].classify_income()

        print("Cập nhật thành công!")

    def delete_employee(self):
        del_id = input("Nhập mã NV cần xóa: ").strip().upper()

        index = self.check_id(del_id)

        if index == -1:
            print(f"Mã NV {del_id} không tồn tại!")
            return

        confirm = input(
            "Bạn có chắc muốn xóa nhân viên này không? (Y/N): "
        ).strip().upper()

        if confirm == "Y":
            self.employees.pop(index)
            print("Xóa nhân viên thành công!")
        elif confirm == "N":
            print("Đã hủy thao tác xóa!")
        else:
            print("Vui lòng nhập Y hoặc N!")

    def search_employee(self):
        search_id = input("Nhập mã NV cần tìm: ").strip().upper()

        index = self.check_id(search_id)

        if index == -1:
            print("Không tìm thấy nhân viên!")
            return

        emp = self.employees[index]

        table = [[
            emp.id,
            emp.name,
            f"{emp.salary_day:,}",
            emp.work_days,
            f"{emp.allowance:,}",
            f"{emp.total_income:,}",
            emp.income_type
        ]]

        header = [
            "ID",
            "HỌ TÊN",
            "LƯƠNG/NGÀY",
            "SỐ NGÀY CÔNG",
            "PHỤ CẤP",
            "TỔNG THU NHẬP",
            "LOẠI THU NHẬP"
        ]

        print(tabulate(table, headers=header, tablefmt="grid"))

    def statistics(self):
        pass


def main():
    employees = EmployeeManager()

    while True:
        choice = input("""================ MENU ================
1. Hiển thị danh sách nhân viên
2. Thêm nhân viên mới
3. Cập nhật nhân viên
4. Xóa nhân viên
5. Tìm kiếm nhân viên
6. Thoát
=====================================
Nhập lựa chọn của bạn: """)

        match choice:
            case '1':
                employees.show_all()

            case '2':
                employees.add_employee()

            case '3':
                employees.update_employee()

            case '4':
                employees.delete_employee()

            case '5':
                employees.search_employee()

            case '6':
                print("Thoát chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ!!!")


if __name__ == "__main__":
    main()