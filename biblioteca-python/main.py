from library import Library


def print_menu():
    print("\n=== Sistema de Biblioteca ===")
    print("1. Adicionar livro")
    print("2. Listar todos os livros")
    print("3. Buscar livro")
    print("4. Emprestar livro")
    print("5. Devolver livro")
    print("6. Ver empréstimos ativos")
    print("7. Remover livro")
    print("0. Sair")


def input_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Por favor, insira um número válido.")


def main():
    lib = Library()

    while True:
        print_menu()
        choice = input("\nEscolha uma opção: ").strip()

        if choice == "1":
            print("\n--- Adicionar Livro ---")
            title = input("Título: ").strip()
            author = input("Autor: ").strip()
            isbn = input("ISBN: ").strip()
            year = input_int("Ano: ")
            genre = input("Gênero: ").strip()
            try:
                book = lib.add_book(title, author, isbn, year, genre)
                print(f"\n✓ Livro adicionado: {book}")
            except ValueError as e:
                print(f"\n✗ Erro: {e}")

        elif choice == "2":
            books = lib.list_books()
            if not books:
                print("\nNenhum livro cadastrado.")
            else:
                print(f"\n--- {len(books)} livro(s) cadastrado(s) ---")
                for b in books:
                    print(f"  {b}")

        elif choice == "3":
            query = input("\nBuscar por título, autor ou gênero: ").strip()
            results = lib.search(query)
            if not results:
                print("Nenhum livro encontrado.")
            else:
                print(f"\n{len(results)} resultado(s):")
                for b in results:
                    print(f"  {b}")

        elif choice == "4":
            book_id = input_int("\nID do livro: ")
            borrower = input("Nome do solicitante: ").strip()
            try:
                loan = lib.lend_book(book_id, borrower)
                print(f"\n✓ Empréstimo registrado: {loan}")
            except ValueError as e:
                print(f"\n✗ Erro: {e}")

        elif choice == "5":
            loan_id = input_int("\nID do empréstimo: ")
            try:
                loan = lib.return_book(loan_id)
                print(f"\n✓ Devolução registrada: {loan}")
            except ValueError as e:
                print(f"\n✗ Erro: {e}")

        elif choice == "6":
            loans = lib.active_loans()
            if not loans:
                print("\nNenhum empréstimo ativo.")
            else:
                print(f"\n--- {len(loans)} empréstimo(s) ativo(s) ---")
                for l in loans:
                    print(f"  {l}")

        elif choice == "7":
            book_id = input_int("\nID do livro a remover: ")
            try:
                book = lib.remove_book(book_id)
                print(f"\n✓ Livro removido: {book}")
            except ValueError as e:
                print(f"\n✗ Erro: {e}")

        elif choice == "0":
            print("\nAté logo!")
            break

        else:
            print("\nOpção inválida.")


if __name__ == "__main__":
    main()
