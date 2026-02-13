from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///testcases.db")
Base = declarative_base()

class TestCase(Base):
    __tablename__ = "testcases"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    expected = Column(String)

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)