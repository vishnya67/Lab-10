grades = [45, 85, 90, 67, 33, 78, 92, 100, 55]
old_grades = filter(lambda x: x >= 60, grades)
new_grades = map(lambda x: int(round((x / 100) * 12)), old_grades)
result = list(new_grades)
print(result)
