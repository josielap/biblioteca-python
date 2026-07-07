import pytest
import os
from library import Library


@pytest.fixture(autouse=True)
def clean_data():
    yield
    if os.path.exists("data.json"):
        os.remove("data.json")


def make_lib():
    return Library()


def test_add_book():
    lib = make_lib()
    book = lib.add_book("Clean Code", "Robert Martin", "978-0132350884", 2008, "Tecnologia")
    assert book.id == 1
    assert book.available is True


def test_duplicate_isbn_raises():
    lib = make_lib()
    lib.add_book("Livro A", "Autor", "111", 2020, "Ficção")
    with pytest.raises(ValueError):
        lib.add_book("Livro B", "Autor", "111", 2021, "Ficção")


def test_search():
    lib = make_lib()
    lib.add_book("Python Fluente", "Luciano Ramalho", "222", 2022, "Tecnologia")
    lib.add_book("Dom Casmurro", "Machado de Assis", "333", 1899, "Literatura")
    assert len(lib.search("python")) == 1
    assert len(lib.search("tecnologia")) == 1


def test_lend_and_return():
    lib = make_lib()
    book = lib.add_book("O Alquimista", "Paulo Coelho", "444", 1988, "Literatura")
    loan = lib.lend_book(book.id, "João")
    assert not book.available
    lib.return_book(loan.id)
    assert book.available
    assert loan.is_returned


def test_lend_unavailable_raises():
    lib = make_lib()
    book = lib.add_book("Livro X", "Autor", "555", 2000, "Ficção")
    lib.lend_book(book.id, "Maria")
    with pytest.raises(ValueError):
        lib.lend_book(book.id, "Pedro")


def test_remove_book():
    lib = make_lib()
    book = lib.add_book("Livro Y", "Autor", "666", 2001, "Ficção")
    lib.remove_book(book.id)
    assert len(lib.list_books()) == 0


def test_remove_lent_book_raises():
    lib = make_lib()
    book = lib.add_book("Livro Z", "Autor", "777", 2002, "Ficção")
    lib.lend_book(book.id, "Ana")
    with pytest.raises(ValueError):
        lib.remove_book(book.id)
