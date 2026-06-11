from book import Book

def test_init():
    book = Book("The Alchemist", "Paulo Coelho")
    assert book.title == "The Alchemist"
    assert book.author == "Paulo Coelho"
    assert book.available == True


def test_borrow_available():
    book = Book("The Alchemist", "Paulo Coelho")
    assert book.borrow() == True
    assert book.available == False


def test_borrow_not_available():
    book = Book("The Alchemist", "Paulo Coelho")
    book.borrow()
    assert book.borrow() == False
    assert book.available == False


def test_return_book():
    book = Book("The Alchemist", "Paulo Coelho")
    book.borrow()
    book.return_book()
    assert book.available == True