from sqlalchemy.orm import sessionmaker
from database import engine
from decorators import with_session
from models import User
class UserServices:
    @with_session
    def add_user(self, email=None, password=None, session=None):
        user = User(email=email,password=password)
        session.add(user)


    def get_user(self, email):
        session = sessionmaker(bind=engine)
        session = session()
        query = session.query(User)
        users = query.filter(User.email==email)
        print(users[0].password)
        return users

s = UserServices()
# s.add_user(email='super@gmail.com', password='12345', session=s)
s.get_user(email='super@gmail.com')