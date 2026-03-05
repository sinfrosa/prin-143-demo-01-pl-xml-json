import py_serializable

@py_serializable.serializable_class
class Retail:
  def __init__(self, *, ProductName: str, ProductID: int, Price: float, Description: str, Category: str, Stock: int) -> None:
    self._ProductName = ProductName
    self._ProductID = ProductID
    self._Price = Price
    self._Description = Description
    self._Category = Category
    self._Stock = Stock

  @property
  def productName(self) -> str:
    return self._ProductName

  @property
  def productID(self) -> int:
    return self._ProductID

  @property
  def price(self) -> float:
    return self._Price
  
  @property
  def description(self) -> str:
    return self._Description

  @property
  def category(self) -> str:
    return self._Category

  @property
  def stock(self) -> int:
    return self._Stock