# 2. Clean up a list of messy user inputs ["  rahul ", "PRIYA", "  Ankit_99 "] by stripping extra spaces and converting them to lowercase.
name = map(lambda x: x.strip().lower(), [
    "  rahul ", "PRIYA", "  Ankit_99 "])
print(list(name))
