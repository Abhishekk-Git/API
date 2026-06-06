from db import employees

def create_employee(data):
    emp = {
        'id': len(employees)+1,
        'name':data.get('name'),
        'age': data.get('age'),
        'role':data.get('role')
    }
    employees.append(emp)
    return emp

def get_employees():
    return employees

def get_employee(emp_id):
    for emp in employees:
        if emp['id'] == emp_id:
            return emp
    return None

def update_employee(emp_id, data):
    for emp in employees:
        if emp["id"] == emp_id:
            emp.update(data)
            return emp
    return None

def delete_employee(emp_id):
    for emp in employees:
        if emp["id"] == emp_id:
            employees.remove(emp)
            return True
    return False