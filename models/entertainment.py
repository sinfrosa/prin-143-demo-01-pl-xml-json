import py_serializable

@py_serializable.serializable_class
class Entertainment:
  def __init__(self, *, MovieName: str, MovieID: int, Rating: float, Synopsis: str, Category: str) -> None:
    self._MovieName = MovieName
    self._MovieID = MovieID
    self._Rating = Rating
    self._Synopsis = Synopsis
    self._Category = Category

  @property
  def name(self) -> str:
    return self._MovieName

  @property
  def id(self) -> int:
    return self._MovieID

  @property
  def rating(self) -> float:
    return self._Rating

  @property
  def synopsis(self) -> str:
    return self._Synopsis

  @property
  def category(self) -> str:
    return self._Category