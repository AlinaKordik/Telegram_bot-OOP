import sqlalchemy as sq
from sqlalchemy import create_engine, BigInteger, Integer, String
from sqlalchemy.orm import declarative_base, relationship
from config import Session

#Base class for models

Base = declarative_base()

#Model BD
class User(Base):
    __tablename__ = 'user'

    id = sq.Column(sq.Integer, primary_key=True)
    telegram_id = sq.Column(sq.BigInteger, unique=True, nullable=False)
    username = sq.Column(sq.String(100))

class Word(Base):
    __tablename__ = 'word'
    id = sq.Column(sq.Integer, primary_key=True)
    russian_word = sq.Column(sq.String(30))
    english_word = sq.Column(sq.String(40))

    def __str__(self):
        return f' {self.russian_word}: ({self.english_word})'


class UserAnswer(Base):
    __tablename__ = 'user_answer'
    id = sq.Column(sq.Integer, primary_key=True)
    user_id = sq.Column(sq.Integer, sq.ForeignKey('user.id'), nullable = False)
    word_id = sq.Column(sq.Integer, sq.ForeignKey('word.id'), nullable = False)

    user = relationship(User, backref='user_answer')
    word = relationship(Word, backref= 'user_answer')



def create_tables(engine):
    # Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

def add_new_word(new_word):
    with Session as session:
        new_word = input('').lower().strip()
       if new_word == data['russian_word'].lower().strip()
           print(f'[new_word] already exist, please try another word.')

       else:
           new_word = Word(id, russian_word )





















