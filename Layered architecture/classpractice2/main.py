from service.studentservice import StudentService
from model.student import Student

serve = StudentService()


while True:
    print("1.Add student")
    print("2.Display Student ")
    print("3.Search Student by name")
    print("4.delete Student by name")
    
    print("5 Exit")
    choice=int(input("Enter your choice: "))
    match choice:
        case 1:
            sroll = int(input("Enter student roll no :"))
            sname = input("Enter student name :")
            sage = int(input("Enter student age: "))
            smarks = int(input("Enter your marks :"))
            student = Student(sroll,sname,sage,smarks)
            serve.add_st(student)
        case 2:
            serve.disp_all_stud()
        case 3:
            sname = input("Enter student name ")
            serve.search_by_name(sname)
        case 4:
            sname = input("Enter student name ")
            serve.deleteby_name(sname)
        
        case 5:  
            print("application closed")
        case __:
            print("invalid choice")