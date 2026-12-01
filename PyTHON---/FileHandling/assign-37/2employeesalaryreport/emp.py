with open("employees.txt","w") as f:
    n = int(input("Enter number of employees: "))
    for i in range(n):
        id = input("Enter employee id :")
        name = input("Enter Employee Name :")
        dep = input("Enter your department :")
        salary = int(input("Enter your salary"))
        f.write(f"{id},{name},{dep},{salary}\n")

try:
    with open("employees.txt","r") as f:
        total_salary = 0
        print("-"*20)
        for line in f:
            eachblock = line.strip().split(",")

            total_salary+=int(eachblock[3])

            if int(eachblock[3])>50000:
                print(f"{eachblock[0]} {eachblock[1]} {eachblock[2]} {eachblock[3]}")
        print("-"*20)
except FileNotFoundError as e:
    print("File is not found here...")

avsalary = total_salary/n
print(F"Average Salary :{avsalary}")