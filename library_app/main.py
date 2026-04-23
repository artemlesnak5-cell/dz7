from models import LibraryManager


def print_authors_list(authors):
    if not authors:
        print("Список авторов пуст")
        return

    print("\n" + "=" * 50)
    print("СПИСОК АВТОРОВ")
    print("=" * 50)
    for author in authors:
        print(f"ID: {author.id} | Имя: {author.name}")
    print("=" * 50 + "\n")


def main():
    manager = LibraryManager('database.db')

    manager.create_tables()

    print("\n" + "=" * 60)
    print("ДЕМОНСТРАЦИЯ CRUD ОПЕРАЦИЙ ДЛЯ AUTHOR")
    print("=" * 60)

    print("\n--- 1. ДОБАВЛЕНИЕ АВТОРОВ ---")
    manager.add_author("Лев Толстой")
    manager.add_author("Федор Достоевский")
    manager.add_author("Антон Чехов")
    manager.add_author("Александр Пушкин")

    print("\n--- 2. ПОЛУЧЕНИЕ ВСЕХ АВТОРОВ ---")
    all_authors = manager.get_all_authors()
    print_authors_list(all_authors)

    print("\n--- 3. ПОИСК АВТОРА ПО ID ---")
    author = manager.find_author_by_id(2)
    if author:
        print(f"Найден автор: ID={author.id}, Имя={author.name}")
    else:
        print("Автор не найден")

    print("\n--- Поиск несуществующего ID ---")
    not_found = manager.find_author_by_id(99)
    if not_found:
        print(f"Найден: {not_found.name}")
    else:
        print("Автор с ID 99 не найден")

    print("\n--- 4. ОБНОВЛЕНИЕ ИМЕНИ АВТОРА ---")
    manager.update_author(3, "Антон Павлович Чехов")

    manager.update_author(99, "Тестовый Автор")

    print("\n--- 5. СПИСОК АВТОРОВ ПОСЛЕ ОБНОВЛЕНИЯ ---")
    all_authors_after_update = manager.get_all_authors()
    print_authors_list(all_authors_after_update)

    print("\n--- 6. УДАЛЕНИЕ АВТОРА ---")
    manager.delete_author(4)

    print("\n--- СПИСОК АВТОРОВ ПОСЛЕ УДАЛЕНИЯ ---")
    all_authors_after_delete = manager.get_all_authors()
    print_authors_list(all_authors_after_delete)

    print("\n" + "=" * 60)
    print("ИТОГОВАЯ СТАТИСТИКА")
    print("=" * 60)
    final_authors = manager.get_all_authors()
    print(f"Всего авторов в базе данных: {len(final_authors)}")
    for author in final_authors:
        print(f"  • {author.name} (ID: {author.id})")
    print("=" * 60)


if __name__ == "__main__":
    main()