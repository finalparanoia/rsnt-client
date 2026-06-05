from requests import Session
from pydantic import AnyHttpUrl, BaseModel, Field
from uuid import uuid4
from time import time
class Config(BaseModel):
    endpoint: AnyHttpUrl


def str_uuid():
    return str(uuid4())


def int_time():
    return int(time())


class Event(BaseModel):
    event: str = "message"
    id: str = Field(default_factory=str_uuid)
    message: str
    priority: int
    time: int = Field(default_factory=int_time)
    title: str
    topic: str


class Notification:

    def __init__(self, endpoint: str):
        self.session = Session()
        self.config = Config(
            endpoint=AnyHttpUrl(endpoint)
        )
        self.session.headers.update({'User-Agent': 'Mozilla/5.0'})


    def send(self, topic: str, title: str = None, content: str = "", priority: int = 3):
        url = f"{self.config.endpoint}{topic}"

        self.session.headers.update({'priority': str(priority)})

        if title:
            self.session.headers.update({'Title': title})
        elif 'Title' in self.session.headers:
            self.session.headers.pop('Title')

        respond = self.session.post(url, data=content)
        respond.raise_for_status()
        return respond


if __name__ == "__main__":
    n = Notification(endpoint="http://127.0.0.1:8080")
    n.send("123")
