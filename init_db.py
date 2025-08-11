# init_db.py
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:1234@localhost:5432/game_db"

engine = create_engine(DATABASE_URL)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)

Base.metadata.drop_all(engine)  # 기존 테이블 삭제
Base.metadata.create_all(engine)  # 새로 생성

Session = sessionmaker(bind=engine)
session = Session()

session.add(User(name="초보자"))
session.commit()

print("DB 초기화 완료!")
