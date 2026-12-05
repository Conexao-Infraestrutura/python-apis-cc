from .database import Base
from sqlalchemy import Column, Integer, String, Boolean
<<<<<<< HEAD
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP
=======
>>>>>>> refs/remotes/origin/main

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
<<<<<<< HEAD
    published = Column(Boolean, server_default='TRUE', default=True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
=======
    published = Column(Boolean, default=True)
>>>>>>> refs/remotes/origin/main
