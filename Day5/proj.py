employees = {}
vendors = {}


def main():
	while True:
		print("\n1. Add employee\n2. Add vendor\n3. Add vendor product")
		print("4. Show employees and vendors\n5. Exit")
		choice = input("Choose an option: ").strip()

		if choice == "1":
			emp_id = input("Employee ID: ").strip()
			name = input("Employee name: ").strip()
			if not emp_id or not name:
				print("Employee ID and name are required.")
			elif emp_id in employees:
				print("Employee ID already exists.")
			else:
				employees[emp_id] = name
				print("Employee added.")
		elif choice == "2":
			name = input("Vendor name: ").strip()
			if not name:
				print("Vendor name is required.")
			elif name in vendors:
				print("Vendor already exists.")
			else:
				vendors[name] = []
				print("Vendor added.")
		elif choice == "3":
			name = input("Vendor name: ").strip()
			if name not in vendors:
				print("Vendor not found.")
				continue
			product = input("Product name: ").strip()
			if not product:
				print("Product name is required.")
				continue
			vendors[name].append(product)
			print("Product added.")
		elif choice == "4":
			print("\nEmployees:")
			for emp_id, name in employees.items():
				print(f"{emp_id}: {name}")
			print("\nVendors and products:")
			for name, products in vendors.items():
				print(f"{name}: {', '.join(products) or 'No products'}")
		elif choice == "5":
			break
		else:
			print("Invalid option.")


if __name__ == "__main__":
	main()
