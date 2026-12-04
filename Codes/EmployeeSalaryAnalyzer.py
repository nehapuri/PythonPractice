# Write a Python program that:
# 1. Filters employees whose salary is greater than 55,000.
# 2. Calculates the average salary of the filtered employees.
# 3. Returns the filtered employees and average salary using a function.

employees = [
    {"name": "Alice", "salary": 60000},
    {"name": "Bob", "salary": 45000},
    {"name": "Charlie", "salary": 75000},
    {"name": "David", "salary": 55000},
    {"name": "Eva", "salary": 90000}
]


def analyzer(employees):
    sum_sal, count = 0,0
    emp_list = []
    for employee in employees:
        if employee["salary"] > 55000:
            count +=1
            sum_sal += employee["salary"]
            emp_list.append(employee)
    return {
        "employees":emp_list,
        "average_salary": sum_sal/count
        if count else None
    }

# Give me all employees whose salary is above 55,000, sorted by salary from highest to lowest.
def sort_desc(emp_list, average_salary):
    return sorted(emp_list, key=lambda x:x["salary"], reverse=True), average_salary

if __name__ == '__main__':
    result = analyzer(employees)
    emp_list = result["employees"]
    average_salary = result["average_salary"]

    print(sort_desc(emp_list, average_salary))
