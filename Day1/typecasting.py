# create a product with details like name , ID, vendor, cost, and status
n= input("Product name: ")
i= int(input("Product ID: "))
v= input("Product Vendor: ")
c= float(input("Product Cost: "))
s= input("Product Status (True/False): ").strip().lower() == 'true'
print(f''' Product Name is:{n}
Product ID is: {i}
Product Vendor is: {v}
Product Cost is: {c}
Product Status is: {s}
''')

