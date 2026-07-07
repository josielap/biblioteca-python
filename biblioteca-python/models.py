from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class Book:
    title: str
    author: str
    isbn: str
    year: int
    genre: str
    available: bool = True
    id: int = field(default=0)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "year": self.year,
            "genre": self.genre,
            "available": self.available,
        }

    def __str__(self) -> str:
        status = "Disponível" if self.available else "Emprestado"
        return f"[{self.id}] {self.title} - {self.author} ({self.year}) | {status}"


@dataclass
class Loan:
    book_id: int
    borrower_name: str
    loan_date: date = field(default_factory=date.today)
    return_date: Optional[date] = None
    id: int = field(default=0)

    @property
    def is_returned(self) -> bool:
        return self.return_date is not None

    def __str__(self) -> str:
        status = f"Devolvido em {self.return_date}" if self.is_returned else "Em aberto"
        return f"Empréstimo #{self.id} | Livro ID: {self.book_id} | {self.borrower_name} | {status}"
