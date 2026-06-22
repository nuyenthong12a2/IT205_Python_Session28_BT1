from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    """
    Lớp trừu tượng (Abstract Base Class). Không thể khởi tạo trực tiếp.
    Đóng vai trò là bộ khung chuẩn cho toàn bộ nhân sự.
    """

    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, name, **kwargs):

        super().__init__(**kwargs)
        self.emp_code = emp_code
        self.name = name

        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):

        self._name = " ".join(value.split()).upper()

    def _add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):

        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):

        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        if len(emp_code) == 10 and emp_code.startswith("RKE"):
            return True
        return False

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        if new_rate > 0:
            cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, name, **kwargs):
        super().__init__(emp_code=emp_code, name=name, **kwargs)
        self.teaching_slots = 0

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (
            self.teaching_slots * 500000
        )

    def update_kpi(self, progress=1):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.conduct_class()

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, name, **kwargs):
        super().__init__(emp_code=emp_code, name=name, **kwargs)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (
            self.revenue_generated * 0.05
        )

    def update_kpi(self, revenue):
        if revenue <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += revenue


class HybridManager(Lecturer, AdmissionStaff):
    """
    Đa kế thừa (Multiple Inheritance):
    Kế thừa cả số ca dạy từ Lecturer và doanh số từ AdmissionStaff.
    """

    def __init__(self, emp_code, name):
        super().__init__(emp_code=emp_code, name=name)

    def calculate_salary(self):
        # Tích hợp cơ chế tính lương của cả Giảng viên và Tuyển sinh
        base_salary = self.working_hours * self.base_salary_rate
        lecturer_bonus = self.teaching_slots * 500000
        admission_commission = self.revenue_generated * 0.05
        return base_salary + lecturer_bonus + admission_commission


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}."
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"[Hệ thống TCB Doanh nghiệp]: Khởi tạo giao dịch...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Chuyển khoản thành công {amount:,.0f} VND cho mã NV: {employee.emp_code}."
        )


def execute_payroll(payment_service, employee, amount):
    """
    Hàm minh họa Duck Typing. Không cần biết payment_service là VCB hay TCB.
    Chỉ cần nó có phương thức 'transfer_salary'.
    """

    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print(
            "\n[LỖI] Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật."
        )


def main():
    employees = []
    current_employee = None

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")

        choice = input("Chọn chức năng (1-7): ")

        if choice == "1":
            print("--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")

            try:
                emp_type = input("Chọn loại nhân sự (1-3): ")
                emp_code = input("Nhập mã nhân sự 10 ký tự: ")

                if not BaseEmployee.validate_employee_code(emp_code):
                    print(
                        "Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE."
                    )
                    continue

                name = input("Nhập họ và tên: ")

                if emp_type == "1":
                    emp = Lecturer(emp_code, name)
                    print("Tuyển dụng Giảng viên thành công!")
                elif emp_type == "2":
                    emp = AdmissionStaff(emp_code, name)
                    print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
                elif emp_type == "3":
                    emp = HybridManager(emp_code, name)
                    print("Tuyển dụng Hybrid Manager thành công!")
                else:
                    print("Loại nhân sự không hợp lệ.")
                    continue

                print(f"Tên nhân sự: {emp.name}")
                employees.append(emp)
                current_employee = emp

            except TypeError as e:
                print(
                    f"[LỖI BẢO MẬT] Không thể khởi tạo trực tiếp từ Lớp trừu tượng: {e}"
                )

        elif choice == "2":
            if not current_employee:
                print("Vui lòng tuyển dụng và chọn nhân sự trước.")
                continue

            print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {current_employee.__class__.__name__}")
            print(f"Tổ chức: {current_employee.company_name}")
            print(f"Mã nhân sự: {current_employee.emp_code}")
            print(f"Họ và tên: {current_employee.name}")
            print(f"Số giờ làm việc: {current_employee.working_hours} giờ")

            if hasattr(current_employee, "teaching_slots"):
                print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
            if hasattr(current_employee, "revenue_generated"):
                print(
                    f"Doanh số mang về: {current_employee.revenue_generated:,.0f} VND"
                )

            print(f"\n[DEBUG MRO]: {current_employee.__class__.mro()}")

        elif choice == "3":
            if not current_employee:
                print("Vui lòng tuyển dụng nhân sự trước.")
                continue

            print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")
            task = input("Chọn tác vụ (1-2): ")

            try:

                if task == "1":
                    if hasattr(current_employee, "conduct_class"):
                        current_employee.conduct_class()
                        print(
                            "Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy."
                        )
                        print(
                            f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca."
                        )
                        print(f"Số giờ làm việc tích lũy: +2 giờ.")
                    else:
                        print("Lỗi: Nhân sự này không có chức năng giảng dạy.")

                elif task == "2":
                    if isinstance(current_employee, (AdmissionStaff, HybridManager)):
                        revenue = float(
                            input("Nhập giá trị doanh số hợp đồng mới mang về: ")
                        )
                        current_employee.update_kpi(revenue)
                        print("\nCập nhật KPI thành công!")
                        print(
                            f"Doanh số tích lũy mới: {current_employee.revenue_generated:,.0f} VND."
                        )
                    else:
                        print(
                            "Lỗi: Chức năng cập nhật doanh số chỉ dành cho Tuyển sinh/Hybrid."
                        )
            except ValueError as ve:
                print(f"[LỖI DỮ LIỆU] {ve}")

        elif choice == "4":
            if not current_employee:
                print("Chưa có nhân sự để tính lương.")
                continue

            salary = current_employee.calculate_salary()
            print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
            print(
                f"Nhân sự: {current_employee.name} (Loại: {current_employee.__class__.__name__})"
            )
            print(
                f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,.0f} VND"
            )
            print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")
            print(
                f"Lương cứng tính theo giờ: {current_employee.working_hours * current_employee.base_salary_rate:,.0f} VND"
            )

            allowance = salary - (
                current_employee.working_hours * current_employee.base_salary_rate
            )
            print(f"Phụ cấp/Hoa hồng (Ca dạy/Doanh số): {allowance:,.0f} VND")
            print(f"Tổng lương thực nhận tháng này: {salary:,.0f} VND")

        elif choice == "5":
            if len(employees) < 2:
                print(
                    "Cần ít nhất 2 nhân sự trong hệ thống để thực hiện tính năng này."
                )
                continue

            print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print(
                f"Nhân sự hiện tại (A): {current_employee.name} (Giờ công: {current_employee.working_hours} giờ)"
            )

            print("Danh sách nhân sự hệ thống:")
            for idx, emp in enumerate(employees):
                if emp != current_employee:
                    print(f"[{idx}] {emp.emp_code} - {emp.name}")

            try:
                target_idx = int(input("Chọn ID nhân sự đối ứng (B) để kiểm tra: "))
                emp_B = employees[target_idx]

                is_less = current_employee < emp_B
                total_hours = current_employee + emp_B

                str_compare = "ÍT HƠN" if is_less else "NHIỀU HƠN HOẶC BẰNG"
                print(
                    f"\n[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A {str_compare} nhân sự B."
                )
                print(
                    f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ."
                )
            except (ValueError, IndexError):
                print("Lựa chọn không hợp lệ.")

        elif choice == "6":
            if not current_employee:
                print("Chưa có nhân sự để chi trả.")
                continue

            print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            print("3. Kiểm thử Bẫy Lỗi (Cổng không hợp lệ)")
            bank_choice = input("Chọn cổng ngân hàng (1-3): ")

            salary_amount = current_employee.calculate_salary()

            if bank_choice == "1":
                bank_service = VietcombankCorporateService()
                execute_payroll(bank_service, current_employee, salary_amount)
            elif bank_choice == "2":
                bank_service = TechcombankCorporateService()
                execute_payroll(bank_service, current_employee, salary_amount)
            elif bank_choice == "3":
                # Đưa vào một Object lạ (vd: String) để kích hoạt Bẫy 4
                execute_payroll("Cổng Ảo Lỗi", current_employee, salary_amount)
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "7":
            print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại.")


if __name__ == "__main__":
    main()
