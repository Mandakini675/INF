with open("attendance.txt","w") as f:
    n = int(input("Enter no of students you have:"))
    for i in range(n):     
        roll = input("Enter your roll no :")
        name = input("Enter Student Name :")
        status = input("present/absent:").lower()
        f.write(f"{roll},{name},{status}\n")
        
        
try:
    with open("attendance.txt","r") as f:
        total_students = 0
        present_student = 0
        absent_student = 0
        for line in f:
            total_students+=1
            block = line.strip().split(",")
            if block[2]=="present":
                present_student+=1
            else:
                absent_student+=1
            
except FileNotFoundError as e:
    print("File is not found here...")
if total_students > 0:
    att_perc = present_student / total_students * 100
else:
    att_perc = 0 
print(f"Attendance Report")
print("-------------------------")
print(f"Total Students:{total_students}")
print(f"Present Students: {present_student}")
print(f"Absent Students: {absent_student}")
print(f"Attendance Percentage: {att_perc}%")