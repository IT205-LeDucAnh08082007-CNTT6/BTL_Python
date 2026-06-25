from library import Library
from book import Book
from student import Student

def display_menu():
    print("\n========== LIBRARY MANAGEMENT ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Add Student")
    print("6. View Students")
    print("7. Search Student")
    print("8. Delete Student")
    print("9. Borrow Book")
    print("10. Return Book")
    print("0. Exit")
    print("========================================")

def main():
    library_manager = Library()

    library_manager.books["B01"] = Book("B01", "Python Basic", "Nguyễn Văn A", 10)
    library_manager.books["B02"] = Book("B02", "OOP Python", "Trần Văn B", 5)
    library_manager.students["SV001"] = Student("SV001", "Lê Đức Anh", "IT-SE")

    while True:
        display_menu()
        user_choice = input("Chọn chức năng (0-10): ").strip()

        match user_choice:
            case "1":  library_manager.add_book()
            case "2":  library_manager.view_books()
            case "3":  library_manager.search_book()
            case "4":  library_manager.delete_book()
            case "5":  library_manager.add_student()
            case "6":  library_manager.view_students()
            case "7":  library_manager.search_student()
            case "8":  library_manager.delete_student()
            case "9":  library_manager.borrow_book()
            case "10": library_manager.return_book()
            case "0":
                print("Hệ thống đã đóng. Cảm ơn bạn đã sử dụng Library Management Pro!")
                break
            case _:
                print("[Lỗi]: Lựa chọn không hợp lệ, vui lòng nhập lại từ 0 đến 10!")

if __name__ == "__main__":
    main()