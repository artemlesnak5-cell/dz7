from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker

Base = declarative_base()


class Author(Base):
    __tablename__ = 'authors'

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String, nullable=False)

    books = relationship("Book", back_populates="author")

    def __repr__(self):
        return f"Author(id={self.id}, name='{self.name}')"


class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    title = Column(String, nullable=False)
    author_id = Column(Integer, ForeignKey('authors.id'), nullable=False)
    year = Column(Integer)
    isbn = Column(String)

    author = relationship("Author", back_populates="books")

    def __repr__(self):
        return f"Book(id={self.id}, title='{self.title}', author_id={self.author_id})"


class Reader(Base):
    __tablename__ = 'readers'

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    firstName = Column(String, nullable=False)
    lastName = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    def __repr__(self):
        return f"Reader(id={self.id}, firstName='{self.firstName}', lastName='{self.lastName}', email='{self.email}')"


class LibraryManager:
    def __init__(self, db_path='database.db'):
        self.db_path = db_path
        self.engine = create_engine(f'sqlite:///{db_path}')
        self.Session = sessionmaker(bind=self.engine)

    def create_tables(self):
        Base.metadata.create_all(self.engine)
        print("Таблицы успешно созданы!")

    def get_session(self):
        return self.Session()

    def add_author(self, name):
        session = self.get_session()
        try:
            author = Author(name=name)
            session.add(author)
            session.commit()
            print(f"Автор '{name}' добавлен с ID {author.id}")
            return author
        except Exception as e:
            session.rollback()
            print(f"Ошибка при добавлении автора: {e}")
            return None
        finally:
            session.close()

    def get_all_authors(self):
        session = self.get_session()
        try:
            authors = session.query(Author).all()
            return authors
        finally:
            session.close()

    def find_author_by_id(self, author_id):
        session = self.get_session()
        try:
            author = session.query(Author).filter(Author.id == author_id).first()
            return author
        finally:
            session.close()

    def update_author(self, author_id, new_name):
        session = self.get_session()
        try:
            author = session.query(Author).filter(Author.id == author_id).first()
            if author:
                old_name = author.name
                author.name = new_name
                session.commit()
                print(f"Автор '{old_name}' (ID: {author_id}) переименован в '{new_name}'")
                return True
            else:
                print(f"Автор с ID {author_id} не найден")
                return False
        except Exception as e:
            session.rollback()
            print(f"Ошибка при обновлении автора: {e}")
            return False
        finally:
            session.close()

    def delete_author(self, author_id):
        session = self.get_session()
        try:
            author = session.query(Author).filter(Author.id == author_id).first()
            if author:
                author_name = author.name
                session.delete(author)
                session.commit()
                print(f"Автор '{author_name}' (ID: {author_id}) удален")
                return True
            else:
                print(f"Автор с ID {author_id} не найден")
                return False
        except Exception as e:
            session.rollback()
            print(f"Ошибка при удалении автора: {e}")
            return False
        finally:
            session.close()