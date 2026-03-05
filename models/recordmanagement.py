import py_serializable

@py_serializable.serializable_class
class RecordManagement:
  def __init__(self, *, StudentName: str, StudentID: int, Age: int, CourseYearSection: str, Department: str) -> None:
    self._StudentName = StudentName
    self._StudentID = StudentID
    self._Age = Age
    self._CourseYearSection = CourseYearSection
    self._Department = Department

  @property
  def studentName(self) -> str:
    return self._StudentName

  @property
  def studentID(self) -> int:
    return self._StudentID

  @property
  def age(self) -> int:
    return self._Age

  @property
  def courseYearSection(self) -> str:
    return self._CourseYearSection

  @property
  def department(self) -> str:
    return self._Department