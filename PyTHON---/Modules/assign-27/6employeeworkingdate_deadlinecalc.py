
ASSIGNMENT 6 – EMPLOYEE WORKING DATE & DEADLINE CALCULATOR

You are developing a small HR/Project Management utility.

The HR department wants to calculate important dates related to an employee or project.

Create a menu-driven program that provides the following operations:

========== EMPLOYEE & PROJECT DATE CALCULATOR ==========

1. Calculate Probation End Date
2. Calculate Project Deadline
3. Calculate Notice Period End Date
4. Calculate Days Remaining for Deadline
5. Check Employee Work Anniversary
6. Exit

Enter your choice:
CASE 1 – Calculate Probation End Date

An employee joins an organization on a particular date.

The company has a probation period of a specified number of months/days.

For this assignment, take probation period in days.

Input
Enter your choice: 1

Enter employee joining date (DD-MM-YYYY): 15-07-2026
Enter probation period in days: 90
Output
Joining Date       : 15-07-2026
Probation Period   : 90 days
Probation End Date : 13-10-2026

Students should use:

timedelta(days=...)
CASE 2 – Calculate Project Deadline

A software company starts a project on a particular date.

The project manager gives a deadline in terms of number of days.

Calculate the final deadline.

Input
Enter your choice: 2

Enter project start date (DD-MM-YYYY): 10-09-2026
Enter project duration in days: 120
Output
Project Start Date : 10-09-2026
Project Duration   : 120 days
Project Deadline   : 08-01-2027
Important

The program must correctly handle:

Month changes
Year changes
Leap years

Students should not manually calculate these.

CASE 3 – Calculate Notice Period End Date

An employee resigns from a company.

The employee's notice period is given in days.

Calculate the date on which the notice period ends.

Input
Enter your choice: 3

Enter resignation date (DD-MM-YYYY): 20-09-2026
Enter notice period in days: 60
Output
Resignation Date : 20-09-2026
Notice Period    : 60 days
Last Working Date: 19-11-2026
Additional Test

Students should test:

Resignation Date : 15-12-2026
Notice Period    : 60 days

The program must correctly move into 2027.

CASE 4 – Calculate Days Remaining for Deadline

A project has a deadline.

The program should take:

Current date
Project deadline

and calculate how many days are remaining.

Input
Enter your choice: 4

Enter current date (DD-MM-YYYY): 10-09-2026
Enter project deadline (DD-MM-YYYY): 25-09-2026
Output
Current Date     : 10-09-2026
Project Deadline : 25-09-2026
Days Remaining   : 15 days
If deadline has already passed

Input:

Enter current date (DD-MM-YYYY): 10-09-2026
Enter project deadline (DD-MM-YYYY): 01-09-2026

Output:

Current Date     : 10-09-2026
Project Deadline : 01-09-2026
Deadline Status  : Deadline has already passed
Days Overdue     : 9 days
CASE 5 – Check Employee Work Anniversary

The HR department wants to check whether an employee's work anniversary is today.

Take:

Employee joining date
Current date
Input
Enter your choice: 5

Enter employee joining date (DD-MM-YYYY): 10-09-2020
Enter current date (DD-MM-YYYY): 10-09-2026
Output
Joining Date : 10-09-2020
Current Date : 10-09-2026

Work Anniversary: YES
Completed Years  : 6 years
If anniversary is not today

Input:

Enter your choice: 5

Enter employee joining date (DD-MM-YYYY): 15-05-2022
Enter current date (DD-MM-YYYY): 10-09-2026

Output:

Joining Date : 15-05-2022
Current Date : 10-09-2026

Work Anniversary: NO
Completed Years  : 4 years
CASE 6 – Exit
Enter your choice: 6

Thank you for using Employee & Project Date Calculator!
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

def calc_prob_end_date():
   joining = input("Enter employee joining date (DD-MM-YYYY): ")
   period_days = int(input("Enter probation period in days: "))
   
   j_date = datetime.strptime(joining,"%d-%m-%Y")
   prob_date = j_date + timedelta(days = period_days)
   print("="*20)
   print("Joining Date       : ",j_date.strftime("%d-%m-%Y"))
   print("Probation Period   : ",period_days," days")
   print("Probation End Date : ",prob_date.strftime("%d-%m-%Y"))
   print("="*20)

def Calcu_deadline():
   proj = input("Enter project start date (DD-MM-YYYY): ")
   durat_ = int(input("Enter project duration in days: "))
   p_date = datetime.strptime(proj,"%d-%m-%Y")
   deadl_ine = p_date + timedelta(days = durat_)
   print("Project Start Date : ",p_date.strftime("%d-%m-%Y"))
   print("Project Duration   : ",durat_)
   print("Project Deadline   : ",deadl_ine.strftime("%d-%m-%Y"))



def calc_notice_per_end_d():    

    regis = input("Enter resignation date (DD-MM-YYYY): ")
    period = int(input("Enter notice period in days: "))
    regis_date = datetime.strptime(regis,"%d-%m-%Y")
    l_date_would = regis_date + timedelta(days = period)

    print("Resignation Date : ",regis_date.strftime("%d-%m-%Y"))
    print("Notice Period    : ",period)
    print("Last Working Date: ",l_date_would.strftime("%d-%m-%Y"))


def calc_day_remain_fdeadline():

    curr = input("Enter current date (DD-MM-YYYY): ")
    dealine = input("Enter project deadline (DD-MM-YYYY): ")
    curr_date = datetime.strptime(curr,"%d-%m-%Y")
    deadline_date = datetime.strptime(deadline, "%d-%m-%Y")

    difference = deadline_date - curr_date

    print("\nCurrent Date     :", curr_date.strftime("%d-%m-%Y"))
    print("Project Deadline :", deadline_date.strftime("%d-%m-%Y"))

    if difference.days > 0:
        print("Days Remaining   :", difference.days, "days")
    elif difference.days < 0:
        print("Deadline Status  : Deadline has already passed")
        print("Days Overdue     :", abs(difference.days), "days")
    else:
        print("Deadline Status  : Deadline is today")

CASE 5 – Check Employee Work Anniversary

The HR department wants to check whether an employee's work anniversary is today.

Take:

Employee joining date
Current date
Input
Enter your choice: 5

Enter employee joining date (DD-MM-YYYY): 10-09-2020
Enter current date (DD-MM-YYYY): 10-09-2026
Output
Joining Date : 10-09-2020
Current Date : 10-09-2026

Work Anniversary: YES
Completed Years  : 6 years
If anniversary is not today

Input:

Enter your choice: 5

Enter employee joining date (DD-MM-YYYY): 15-05-2022
Enter current date (DD-MM-YYYY): 10-09-2026

Output:

Joining Date : 15-05-2022
Current Date : 10-09-2026

Work Anniversary: NO
Completed Years  : 4 years


while True:

    print("\n========== EMPLOYEE & PROJECT DATE CALCULATOR ==========")
    print("1. Calculate Probation End Date")
    print("2. Calculate Project Deadline")
    print("3. Calculate Notice Period End Date")
    print("4. Calculate Days Remaining for Deadline")
    print("5. Check Employee Work Anniversary")
    print("6. Exit")

    choice = input("Enter your choice: ")

    match choice:

        case "1":
            # Calculate Probation End Date
            calc_prob_end_date()
            
        case "2":
            # Calculate Project Deadline
            
            Calcu_deadline():


        case "3":
            # Calculate Notice Period End Date
            calc_notice_per_end_d()

        case "4":
            # Calculate Days Remaining for Deadline
            calc_day_remain_fdeadline()

        case "5":
            # Check Employee Work Anniversary
            pass

        case "6":
            print("Exiting...")
            break

        case _:
            print("Invalid choice!")