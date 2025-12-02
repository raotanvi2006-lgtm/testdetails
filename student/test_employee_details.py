
from employee_details import employee_det
def test_employee_det():
    expected_output = (
         "employee name: Alice\n"
         "employee ID: E1001\n"
         "department: IT\n"
         "salary: 55000"
         )
    assert employee_det("Alice","E1001","IT","55000")==expected_output