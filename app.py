import streamlit as st
from library import Book, Library

st.set_page_config(page_title="Digital Library System", layout="centered")

# Initialize Library
if "library" not in st.session_state:
    st.session_state.library = Library()

library = st.session_state.library

st.title("📚 Digital Library System")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Add New Book",
        "Search Book",
        "Borrow Book",
        "Return Book",
        "View All Books",
        "Check Book Availability"
    ]
)

# ➕ Add New Book
if menu == "Add New Book":
    st.subheader("➕ Add New Book")

    book_id = st.number_input("Book ID (e.g 1111)", min_value=1, step=1)
    title = st.text_input("Book Title")
    author = st.text_input("Author Name")
    copies = st.number_input("Total Copies", min_value=1, step=1)

    if st.button("Add Book"):
        if title and author:
            book = Book(book_id, title, author, copies)
            library.add_book(book)
            st.success("Book added successfully!")
        else:
            st.error("Please fill all fields")

# 🔍 Search Book
elif menu == "Search Book":
    st.subheader("🔍 Search Book")

    option = st.radio("Search by", ["Title", "Author"])
    keyword = st.text_input("Enter keyword")

    if st.button("Search"):
        results = (
            library.search_by_title(keyword)
            if option == "Title"
            else library.search_by_author(keyword)
        )

        if results:
            for b in results:
                st.write(f"📖 {b.title} | {b.author}")
        else:
            st.warning("No book found")

# 📥 Borrow Book
elif menu == "Borrow Book":
    st.subheader("📥 Borrow Book")

    user_name = st.text_input("User Name")
    book_id = st.number_input("Book ID", min_value=1, step=1)

    if st.button("Borrow Book"):
        if user_name:
            if library.borrow_book(user_name, book_id):
                st.success("Book borrowed successfully!")
                st.info(f"Borrowed by: {user_name}")
            else:
                st.error("Book not available or invalid Book ID")
        else:
            st.error("Please enter user name")

# 📤 Return Book
elif menu == "Return Book":
    st.subheader("📤 Return Book")

    user_name = st.text_input("User Name")
    book_id = st.number_input("Book ID", min_value=1, step=1)

    if st.button("Return Book"):
        if library.return_book(user_name, book_id):
            st.success("Book returned successfully!")
        else:
            st.error("User name and book ID do not match")

# 📚 View All Books
elif menu == "View All Books":
    st.subheader("📚 All Books")

    if library.books:
        for b in library.books.values():
            st.write(
                f"📖 {b.title} | Author: {b.author} | "
                f"Available: {b.available_copies}/{b.total_copies}"
            )
    else:
        st.info("No books available")

# ✅ Check Book Availability
elif menu == "Check Book Availability":
    st.subheader("✅ Check Book Availability")

    book_id = st.number_input("Book ID", min_value=1, step=1)

    if st.button("Check"):
        if book_id in library.books:
            b = library.books[book_id]
            st.info(f"Available Copies: {b.available_copies}")
        else:
            st.error("Book not found")
