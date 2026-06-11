from library import Library

def test_library_init():
    library = Library()
    assert library.books == []


def test_add_book():
    library = Library()
    library.add_book("The Alchemist", "Paulo Coelho")

    assert len(library.books) == 1
    assert library.books[0].title == "The Alchemist"
    assert library.books[0].author == "Paulo Coelho"
    assert library.books[0].available == True


def test_is_available_exists():
    library = Library()
    library.add_book("The Alchemist", "Paulo Coelho")

    assert library.is_available("The Alchemist") == True


def test_is_available_not_exists():
    library = Library()

    assert library.is_available("Unknown") == False


def test_borrow_book_available():
    library = Library()
    library.add_book("The Alchemist", "Paulo Coelho")

    assert library.borrow_book("The Alchemist") == True
    assert library.is_available("The Alchemist") == False


def test_borrow_book_already_borrowed():
    library = Library()
    library.add_book("The Alchemist", "Paulo Coelho")
    library.borrow_book("The Alchemist")

    assert library.borrow_book("The Alchemist") == False


def test_borrow_book_not_in_library():
    library = Library()

    assert library.borrow_book("Unknown") == False


def test_return_book_valid():
    library = Library()
    library.add_book("The Alchemist", "Paulo Coelho")
    library.borrow_book("The Alchemist")

    assert library.return_book("The Alchemist") == True
    assert library.is_available("The Alchemist") == True


def test_return_book_not_exists():
    library = Library()

    assert library.return_book("Unknown") == False


def test_return_book_already_available():
    library = Library()
    library.add_book("The Alchemist", "Paulo Coelho")

    assert library.return_book("The Alchemist") == True
    assert library.is_available("The Alchemist") == True