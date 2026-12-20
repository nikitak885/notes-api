from abc import ABC, abstractmethod

from app.models.models import Note


class NoteRepository(ABC):
    @abstractmethod
    def add(self, note: Note) -> Note: ...

    @abstractmethod
    def get_all(self) -> list[Note]: ...