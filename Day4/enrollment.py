enrollments = []

for person in range(1, 3):
	print(f"Person {person}")
	name = input("Name: ").strip()
	dob = input("Date of birth (YYYY-MM-DD): ").strip()
	enrollments.append((name, dob))

print("\nEnrolled persons:")
for name, dob in enrollments:
	print(f"Name: {name}, Date of birth: {dob}")
