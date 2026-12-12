import csv
filename=r"C:\Users\Admin\Documents\training\data.csv"
rows= [
    ["name", "age", "city"],
    ["Alice", 30, "London"],
    ["Bob", 25, "New York"],
]

with open(filename, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

with open(filename, "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

        