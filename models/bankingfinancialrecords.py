import py_serializable

@py_serializable.serializable_class
class BankingFinancialRecords:
  def __init__(self, *, ClientName: str, ContactNo: int, Date: str, TransactionType: str, Amount: float, ReferenceID: int) -> None:
    self._ClientName = ClientName
    self._ContactNo = ContactNo
    self._Date = Date
    self._TransactionType = TransactionType
    self._Amount = Amount
    self._ReferenceID = ReferenceID

  @property
  def ClientName(self) -> str:
    return self._ClientName

  @property
  def ContactNo(self) -> int:
    return self._ContactNo

  @property
  def Date(self) -> str:
    return self._Date

  @property
  def TransactionType(self) -> str:
    return self._TransactionType
  
  @property
  def Amount(self) -> float:
    return self._Amount
  
  @property
  def ReferenceID(self) -> int:
    return self._ReferenceID