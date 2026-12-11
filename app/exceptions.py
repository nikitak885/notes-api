class NotFoundError(Exception):
    """Base class for 'thing does not exist' errors."""


class NoteNotFoundError(NotFoundError):
    def __init__(self) -> None:
        super().__init__("Note not found")