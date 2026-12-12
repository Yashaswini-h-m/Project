
with open('data.csv', 'r') as fobj:
    L=fobj.readlines()
    for var in L:
        print(var.strip())


pattern = 'search_text'

with open('data.csv', 'r') as fobj:
    for line in fobj:  # Read the input file one line at a time
        if pattern in line:  # Membership test; print matching lines only
            print(line.strip())


        