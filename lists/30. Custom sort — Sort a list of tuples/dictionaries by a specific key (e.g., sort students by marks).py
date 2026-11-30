# 30. Custom sort — Sort a list of tuples/dictionaries by a specific key (e.g., sort students by marks).
students = [
    ('Rahul', 85),
    ('Priya', 95),
    ('Ankit', 75),
    ('John', 90)
]

students.sort(key=lambda x: x[1], reverse=True)

print(students)
