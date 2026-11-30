# 27. Zip two lists — Combine two lists into a dictionary using zip().
les1 = ['Name', 'year of pass out ', 'CGPI']
les2 = ['Ullasgouda', '20206', '7.63']
les = dict(zip(les1, les2))
print(les)
