from datetime import date
from pydantic import BaseModel, ConfigDict


class User(BaseModel):
    user_id: int
    user_name: str
    user_email: str
    user_department: str
    user_type: str
    user_password: str
    user_password_repeat: str
    # date: date  # Uncomment this line if you need a date field
    
    model_config = ConfigDict(from_attributes=True)


class Topic(BaseModel):
    topic_id: int
    topic_name: str
    # date: date

    model_config = ConfigDict(from_attributes=True)


class Post(BaseModel):
    post_id: int
    user_id: int
    topic_id: str
    post_content: str
    # date: date

    model_config = ConfigDict(from_attributes=True)


class Response(BaseModel):
    response_id: int
    user_id: int
    post_id: int
    response_content: str
    # date: date

    model_config = ConfigDict(from_attributes=True)