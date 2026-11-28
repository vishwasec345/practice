'''Class Requirements
1. Abstract Class – Book
- Store the book title and author.
- Maintain the book's availability status, initially set to True.
- Encapsulate the availability attribute.
- Implement methods to borrow and return a book.
- Define an abstract method display_details().
2. Class – PrintedBook
- Inherit from Book.
- Store an additional attribute shelf_number.
- Implement display_details() to display all printed book information.
3. Class – EBook
- Inherit from Book.
- Store an additional attribute file_size.
- Implement display_details() to display all e-book information.
4. Class – Library
- Maintain an initially empty list of books.
- add_book(book) – Add a book object to the library.
- borrow_book(title) – Borrow a book using its title.
- return_book(title) – Return a borrowed book using its title.
- show_books() – Display details of all books in the library.
Business Rules
1. A book cannot be borrowed if it is already borrowed.
2. A book cannot be returned if it is already available.
3. Display an appropriate message if the requested book doesn't exist.
4. A successfully borrowed book becomes unavailable.
5. A successfully returned book becomes available.
6. Both printed books and e-books must be handled through the same library methods.'''


from abc import  ABC,abstractmethod
class Book(ABC):
    def __init__(self,id,name,author):
        self.name=name
        self.author=author
        self.id=id
        self.__status = True
    def borrows(self):
        self.status=False
    def returns(self):
        self.status = True
    @abstractmethod
    def display_details(self):
        pass
class PrintedBook(Book):
    def __init__(self, id, name, author,shelf_no):
        super().__init__(id, name, author)
        self.shelf_no = shelf_no
    def display_details(self):
        print(f"{self.id}:{self.name} by {self.author} and availability status is {self.status} and its self no is {self.shelf_no}")
class Ebook(Book):
    def __init__(self, id, name, author,size):
        super().__init__(id, name, author)
        self.size=size
    def display_details(self):
        print(f"{self.id}:{self.name} by {self.author} and availability status is {self.status} and its  total size is {self.size}")
class library :
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
        print(self.books)
    def borrow_book(self,title):
        for book in self.books :
            if(book.name==title):
                book.borrows()
                print(f"{title} book has been borrowed availability has been changed")
            else :
                print(f"sorry this book is unavailable now ")
    def return_book(self,title):
        for book in self.books:
            book.returns()
            self.add_book()

        
obj1= PrintedBook(101,'python','vishwajith',12)
lib = library()
lib.add_book(obj1)
