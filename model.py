from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from database import Base


class User(Base):
    __tablename__ = "user"

    user_id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(50), unique=True)
    user_email = Column(String(150), unique=True)
    user_department = Column(String(20))
    user_type = Column(String(20))
    user_password = Column(String(255))
    user_password_repeat = Column(String(255))


class Topic(Base):
    __tablename__ = "topic"

    topic_id = Column(Integer, primary_key=True, index=True)
    topic_name = Column(String(200))


class Post(Base):
    __tablename__ = "user_post"

    post_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.user_id"))
    topic_id = Column(Integer, ForeignKey("topic.topic_id"))
    post_content = Column(Text)
    post_date = Column(DateTime(timezone=True), server_default=func.now())


class Response(Base):
    __tablename__ = "user_response"

    response_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.user_id"))
    post_id = Column(Integer, ForeignKey("user_post.post_id"))
    response_content = Column(Text)
    response_date = Column(DateTime(timezone=True), server_default=func.now())
