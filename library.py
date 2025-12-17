class Book:
    def __init__(self, book_id, title, author, total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def borrow(self):
        if self.available_copies > 0:
            self.available_copies -= 1
            return True
        return False

    def return_book(self):
        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False


class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book_id):
        self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)


class Library:
    def __init__(self):
        self.books = {}   # key = book_id
        self.users = {}   # key = user_name (lowercase)

    # ---------- Book Methods ----------
    def add_book(self, book):
        self.books[book.book_id] = book

    def search_by_title(self, title):
        return [b for b in self.books.values() if title.lower() in b.title.lower()]

    def search_by_author(self, author):
        return [b for b in self.books.values() if author.lower() in b.author.lower()]

    # ---------- User Handling ----------
    def get_user(self, name):
        return self.users.get(name.lower())

    def add_user(self, name):
        user = User(name)
        self.users[name.lower()] = user
        return user

    # ---------- Borrow ----------
    def borrow_book(self, user_name, book_id):
        if book_id not in self.books:
            return False

        book = self.books[book_id]

        if user_name.lower() not in self.users:
            user = self.add_user(user_name)
        else:
            user = self.get_user(user_name)

        if book.borrow():
            user.borrow_book(book_id)
            return True

        return False

    # ---------- Return ----------
    def return_book(self, user_name, book_id):
        user = self.get_user(user_name)

        if user and book_id in self.books:
            if book_id in user.borrowed_books:
                self.books[book_id].return_book()
                user.return_book(book_id)
                return True

        return False
