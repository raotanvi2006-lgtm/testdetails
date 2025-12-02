
def employee_det(name,emp_id,department,salary):
    result=(
        f"employee name:{name}\n"
        f"employee ID:{emp_id}\n"
        f"department:{department}\n"
        f"salary:{salary}"
    )
    return result
if __name__=="__main__":
    name="Alice"
    emp_id="E1001"
    department="IT"
    salary=55000
    print(employee_det(name,emp_id,department,salary))





