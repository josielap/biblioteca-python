import json
import os
from datetime import date
from typing import Optional

from models import Book, Loan


DATA_FILE = "data.json"


class Library:
    def __init__(self):
        self.books: list[Book] = []
        self.loans: list[Loan] = []
        self._book_counter = 1
        self._loan_counter = 1
        self._load()

    # ── persistence ──────────────────────────────────────────────────────────

    def _load(self):
        if not os.path.exists(DATA_FILE):
            return
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        for b in data.get("books", []):
            book = Book(**b)
            self.books.append(book)
            self._book_counter = max(self._book_counter, book.id + 1)

        for l in data.get("loans", []):
            l["loan_date"] = date.fromisoformat(l["loan_date"])
            if l["return_date"]:
                l["return_date"] = date.fromisoformat(l["return_date"])
            loan = Loan(**l)
            self.loans.append(loan)
            self._loan_counter = max(self._loan_counter, loan.id + 1)

    def _save(self):
        data = {
            "books": [b.to_dict() for b in self.books],
            "loans": [
                {
                    "id": l.id,
                    "book_id": l.book_id,
                    "borrower_name": l.borrower_name,
                    "loan_date": l.loan_date.isoformat(),
                    "return_date": l.return_date.isoformat() if l.return_date else None,
                }
                for l in self.loans
            ],
        }
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    # ── books ─────────────────────────────────────────────────────────────────

    def add_book(self, title: str, author: str, isbn: str, year: int, genre: str) -> Book:
        if any(b.isbn == isbn for b in self.books):
            raise ValueError(f"Livro com ISBN {isbn} já cadastrado.")
        book = Book(title=title, author=author, isbn=isbn, year=year, genre=genre, id=self._book_counter)
        self._book_counter += 1
        self.books.append(book)
        self._save()
        return book

    def remove_book(self, book_id: int) -> Book:
        book = self._get_book(book_id)
        if not book.available:
            raise ValueError("Não é possível remover um livro emprestado.")
        self.books.remove(book)
        self._save()
        return book

    def search(self, query: str) -> list[Book]:
        query = query.lower()
        return [
            b for b in self.books
            if query in b.title.lower() or query in b.author.lower() or query in b.genre.lower()
        ]

    def list_books(self, only_available: bool = False) -> list[Book]:
        if only_available:
            return [b for b in self.books if b.available]
        return list(self.books)

    # ── loans ─────────────────────────────────────────────────────────────────

    def lend_book(self, book_id: int, borrower_name: str) -> Loan:
        book = self._get_book(book_id)
        if not book.available:
            raise ValueError(f"O livro '{book.title}' já está emprestado.")
        loan = Loan(book_id=book_id, borrower_name=borrower_name, id=self._loan_counter)
        self._loan_counter += 1
        book.available = False
        self.loans.append(loan)
        self._save()
        return loan

    def return_book(self, loan_id: int) -> Loan:
        loan = self._get_loan(loan_id)
        if loan.is_returned:
            raise ValueError("Este empréstimo já foi encerrado.")
        loan.return_date = date.today()
        book = self._get_book(loan.book_id)
        book.available = True
        self._save()
        return loan

    def active_loans(self) -> list[Loan]:
        return [l for l in self.loans if not l.is_returned]

    # ── helpers ───────────────────────────────────────────────────────────────

    def _get_book(self, book_id: int) -> Book:
        for b in self.books:
            if b.id == book_id:
                return b
        raise ValueError(f"Livro com ID {book_id} não encontrado.")

    def _get_loan(self, loan_id: int) -> Loan:
        for l in self.loans:
            if l.id == loan_id:
                return l
        raise ValueError(f"Empréstimo #{loan_id} não encontrado.")
