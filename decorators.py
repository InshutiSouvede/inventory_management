from sqlalchemy.orm import sessionmaker

from database import engine


def with_session(func):
    def wrapper(self,email,password,session):
        session = sessionmaker(bind=engine)
        session = session()
        print("function params", session,)
        func(self, email, password, session=session)
        session.commit()
    return wrapper