from sqlalchemy import Boolean, Column, Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

bd = create_engine("sqlite:///Database/meubanco.db")


class Base(DeclarativeBase):
    pass


class Usuario(Base):
    __tablename__ = "usuario"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String)
    senha = Column("senha", String)
    email = Column("email", String)
    admin = Column("admin", Boolean, default=False, nullable=False)


Base.metadata.create_all(bind=bd)

Session = sessionmaker(bind=bd)
session = Session()