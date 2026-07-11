from pydantic import BaseModel


class Forum(BaseModel):
    id: int
    name: str
    done: bool = False
    priority: str | None = None
