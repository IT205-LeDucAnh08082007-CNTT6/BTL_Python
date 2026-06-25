from abc import ABC, abstractmethod

class LibraryEntity(ABC):
    @abstractmethod
    def show_info(self) -> str:
        pass


class Book(LibraryEntity):
    def __init__(self, book_id: str, title: str, author: str, quantity: int):
        self.__id = book_id.strip().upper()
        self.title = title.strip()
        self.author = author.strip()
        
        if quantity < 0:
            raise ValueError("Số lượng sách không được âm!")
        self.__quantity = quantity

    @property
    def id(self) -> str:
        return self.__id

    @property
    def quantity(self) -> int:
        return self.__quantity

    @quantity.setter
    def quantity(self, value: int):
        if value < 0:
            raise ValueError("Số lượng sách không được giảm xuống dưới 0!")
        self.__quantity = value

    def show_info(self) -> str:
        return f"{self.__id:<6} | {self.title:<20} | {self.author:<15} | {self.__quantity:<5}"

    @staticmethod
    def create_from_input() -> "Book":
        print("\n--- NHẬP SÁCH MỚI ---")
        while True:
            book_id = input("Nhập mã sách: ").strip()
            if not book_id:
                print("[Lỗi]: Mã sách không được bỏ trống!")
                continue
            break

        title = input("Nhập tên sách: ").strip()
        author = input("Nhập tên tác giả: ").strip()
        
        while True:
            qty_str = input("Nhập số lượng sách: ").strip()
            try:
                quantity = int(qty_str)
                if quantity < 0:
                    print("[Lỗi]: Số lượng không được âm!")
                    continue
                break
            except ValueError:
                print("[Lỗi]: Số lượng phải là một số nguyên hợp lệ!")
                
        return Book(book_id, title, author, quantity)

    @staticmethod
    def get_id_from_input(prompt: str) -> str:
        while True:
            book_id = input(prompt).strip()
            if not book_id:
                print("[Lỗi]: Mã sách không được bỏ trống!")
                continue
            return book_id