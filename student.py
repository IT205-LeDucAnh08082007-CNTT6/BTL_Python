from book import LibraryEntity

class Person(LibraryEntity):
    def __init__(self, person_id: str, name: str):
        self._id = person_id.strip().upper()
        self.name = name.strip().title()

    @property
    def id(self) -> str:
        return self._id


class Student(Person):
    def __init__(self, student_id: str, name: str, class_name: str):
        super().__init__(student_id, name)
        self.class_name = class_name.strip().upper()

    def show_info(self) -> str:
        return f"{self._id:<8} | {self.name:<20} | {self.class_name:<10}"

    @staticmethod
    def create_from_input() -> "Student":
        print("\n--- THÊM SINH VIÊN MỚI ---")
        while True:
            student_id = input("Nhập mã sinh viên: ").strip()
            if not student_id:
                print("[Lỗi]: Mã sinh viên không được bỏ trống!")
                continue
            break

        name = input("Nhập họ và tên sinh viên: ").strip()
        class_name = input("Nhập tên lớp: ").strip()
        return Student(student_id, name, class_name)

    @staticmethod
    def get_id_from_input(prompt: str) -> str:
        while True:
            student_id = input(prompt).strip()
            if not student_id:
                print("[Lỗi]: Mã sinh viên không được bỏ trống!")
                continue
            return student_id