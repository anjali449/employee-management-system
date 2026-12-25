salaries = {1: 60000}
def get_salary(emp_id): return salaries.get(emp_id, 0)
def update_salary(emp_id, amount): salaries[emp_id] = amount
