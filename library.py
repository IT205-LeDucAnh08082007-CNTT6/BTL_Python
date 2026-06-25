from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books: dict[str, Book] = {}
        self.students: dict[str, Student] = {}

    def add_book(self):
        new_book = Book.create_from_input()
        if new_book.id in self.books:
            print(f"[Lỗi]: Mã sách {new_book.id} đã tồn tại trong hệ thống!")
            return
        self.books[new_book.id] = new_book
        print(f"[Thành công]: Đã thêm sách '{new_book.title}' vào thư viện.")

    def view_books(self):
        if not self.books:
            print("Thư viện hiện chưa có sách!")
            return
        print(f"\n{'Mã':<6} | {'Tên Sách':<20} | {'Tác Giả':<15} | {'SL':<5}")
        print("-" * 55)
        for book in self.books.values():
            print(book.show_info())

    def search_book(self):
        print("\n--- TÌM KIẾM SÁCH ---")
        book_id = Book.get_id_from_input("Nhập mã sách cần tìm: ")
        book = self.books.get(book_id.upper())
        if book:
            print(f"[Tìm thấy]: {book.show_info()}")
        else:
            print("Book not found")

    def delete_book(self):
        print("\n--- XÓA SÁCH KHỎI THƯ VIỆN ---")
        book_id = Book.get_id_from_input("Nhập mã sách cần xóa: ")
        target_key = book_id.upper()
        if target_key in self.books:
            del self.books[target_key]
            print(f"[Thành công]: Đã xóa mã sách {book_id} khỏi hệ thống.")
        else:
            print("Book not found")

    def add_student(self):
        new_student = Student.create_from_input()
        if new_student.id in self.students:
            print(f"[Lỗi]: Mã sinh viên {new_student.id} đã tồn tại!")
            return
        self.students[new_student.id] = new_student
        print(f"[Thành công]: Đã thêm sinh viên {new_student.name}.")

    def view_students(self):
        if not self.students:
            print("Danh sách sinh viên rỗng!")
            return
        print(f"\n{'Mã SV':<8} | {'Họ và Tên':<20} | {'Lớp':<10}")
        print("-" * 45)
        for student in self.students.values():
            print(student.show_info())

    def search_student(self):
        print("\n--- TÌM KIẾM SINH VIÊN ---")
        student_id = Student.get_id_from_input("Nhập mã sinh viên cần tìm: ")
        student = self.students.get(student_id.upper())
        if student:
            print(f"[Tìm thấy]: {student.show_info()}")
        else:
            print("[Thông báo]: Không tìm thấy sinh viên ứng với mã này!")

    def delete_student(self):
        print("\n--- XÓA SINH VIÊN ---")
        student_id = Student.get_id_from_input("Nhập mã sinh viên cần xóa: ")
        target_key = student_id.upper()
        if target_key in self.students:
            del self.students[target_key]
            print(f"[Thành công]: Đã xóa sinh viên mã {student_id}.")
        else:
            print("[Thông báo]: Không tìm thấy sinh viên cần xóa!")

    def borrow_book(self):
        print("\n--- THỰC THI MƯỢN SÁCH ---")
        student_id = Student.get_id_from_input("Nhập mã sinh viên mượn sách: ")
        book_id = Book.get_id_from_input("Nhập mã sách muốn mượn: ")

        student = self.students.get(student_id.upper())
        book = self.books.get(book_id.upper())

        if not student:
            print("[Thông báo]: Không tìm thấy mã sinh viên mượn sách!")
            return
        if not book:
            print("Book not found")
            return

        if book.quantity > 0:
            book.quantity -= 1
            print(f"[Thành công]: Sinh viên {student.name} mượn thành công cuốn '{book.title}'.")
        else:
            print(f"[Từ chối]: Sách '{book.title}' đã hết số lượng trên kệ mượn!")

    def return_book(self):
        print("\n--- THỰC THI TRẢ SÁCH ---")
        student_id = Student.get_id_from_input("Nhập mã sinh viên trả sách: ")
        book_id = Book.get_id_from_input("Nhập mã sách cần trả: ")

        student = self.students.get(student_id.upper())
        book = self.books.get(book_id.upper())

        if not student or not book:
            print("[Lỗi]: Thông tin sinh viên hoặc mã sách không hợp lệ!")
            return

        book.quantity += 1
        print(f"[Thành công]: Đã ghi nhận sinh viên {student.name} trả sách '{book.title}'.")