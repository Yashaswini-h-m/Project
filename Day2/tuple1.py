records = (
	'101,raj,sales,pune,1000',
	'102,tom,HR,BGLORE,2000',
	'103,LEOPROD,MUMBAI,3000',
	'104,shan,sales,hyd,400',
	'105,bibu,prod,chennai,5000',
)

total_cost = 0

for record in records:
	fields = record.split(',')
	emp_name = fields[1].title()
	city = fields[-2].upper()
	cost = int(fields[-1])
	total_cost += cost
	print(f'Employee: {emp_name}, City: {city}')

print(f'Total cost: {total_cost}')
