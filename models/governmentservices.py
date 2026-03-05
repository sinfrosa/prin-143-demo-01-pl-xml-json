import py_serializable

@py_serializable.serializable_class
class GovernmentServices:
  def __init__(self, *, Name: str, Age: int, Address: str, Position: str, Partylist: str, Platform: str) -> None:
    self._Name = Name
    self._Age = Age
    self._Address = Address
    self._Position = Position
    self._Partylist = Partylist
    self._Platform = Platform

  @property
  def name(self) -> str:
    return self._Name

  @property
  def age(self) -> int:
    return self._Age

  @property
  def address(self) -> str:
    return self._Address

  @property
  def position(self) -> str:
    return self._Position

  @property
  def partylist(self) -> str:
    return self._Partylist

  @property
  def platform(self) -> str:
    return self._Platform