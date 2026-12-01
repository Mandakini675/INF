from dao.studentdao import StudentDao
class StudentService:
    def add_st(self,stud):
        
        if stud.age<0 >100:
            print("Age can not be negative or this big")
        if stud.name.strip() == "":
            print("Name can not be empty")
            return 
        print("Service : Processing Student")
        
        dao = StudentDao()
        result = dao.add_student(student)

        if result:
            print("Student added successfully")
        else:
            print("Student could not be added")
        
    
    def disp_all_stud(self):
        dao = StudentDao()
        student = dao.getAllStudent()
        if len(student)==0:
            print("No student found")
            return
        for st in student:
            print("="*30)
            print("Roll no :",st.rollno)
            print("Name :",st.name)
            print("Age :",st.age)
            print("Marks :",st.marks)
        print("="*30)

    def search_by_name(self,name):
        dao = StudentDao()
        student = dao.getbyname(name)
        if student is None:
            print("NO student by this name found")
        else:
            for st in student:
                print("Roll no :",st.rollno)
                print("Name :",st.name)
                print("Age :",st.age)
                print("Marks :",st.marks)
            
    def deleteby_name (self,name):
        dao = StudentDao()
        student = dao.deletebyname(name)
        if student>0:
            print("Student record deleted successfully")
        else:
            print("Student not found")