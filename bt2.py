transaction="nguyen van A | PYTHON-01 | 15000000 | paid "
transaction.strip()
parts = transaction.split("-")
student_name = parts[0].title()
course_code = parts[1]
amount = parts[2]
status = parts[3].upper()
print("học viện:", student_name.split())
print("khóa học", course_code.parts())
print("số tiền", amount, "VND".parts())
print("trạng thái", status.upper())