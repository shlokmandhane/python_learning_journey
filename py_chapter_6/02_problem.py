#WAF to print the llength of the list. (list is the parameter)

cities = ["Mumbai", "Nashik", "Pune", "Nagpur"]
Names = ["Shlok", "Pari", "Sid", "Prem"]

def print_len(list):
    print(len(list))


print_len(cities)
print_len(Names)

#WAF to print the elements of a list in a single line. (list is a parameter)

Students = ["Shlok", "Pari", "Sid", "Prem"]

def print_list(list):
    for item in list:
        print(item, end = " ")

print_list(Students)
print() #this will avoid the percentage sign in the terminal.