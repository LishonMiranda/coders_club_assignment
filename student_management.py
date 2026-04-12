import openpyxl, os
from openpyxl.styles import Font, Alignment
from termcolor import cprint, colored

header = ["USN","Name", "Age", "Grade", "Sub1", "Sub2", "Sub3", "Total", "Average"]

if os.path.exists('students.xlsx'):
    wb = openpyxl.load_workbook('students.xlsx')
    ws = wb.active
else:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(header)
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal='center')
    wb.save('students.xlsx')


def create():
    usn = input(colored("Enter the USN of the student: ", 'cyan', attrs=['bold']))
    if not usn:
        print("Enter something...")
        return
    name = input(colored("Enter the name of the student: ", 'cyan', attrs=['bold']))
    if not name:
        print("Enter something...")
        return
    age = input(colored("Enter the age of the student: ", 'cyan', attrs=['bold']))
    if not age:
        print("Enter something...")
        return
    grade = input(colored("Enter the grade of the student: ", 'cyan', attrs=['bold']))
    if not grade:
        print("Enter something...")
        return
    sub = input(colored("Enter the marks for subjects 1-3 inorder separated by spaces: ", 'cyan', attrs=['bold']))
    marks = sub.split()
    if len(marks) != 3:
        print("Enter marks for 3 subjects...")
        return
    try:
        ws.append([usn, name, age, grade, *marks, sum(map(int, marks)), sum(map(int, marks))/3])
        cprint("Student added successfully.", 'green', attrs=['bold'])
        wb.save('students.xlsx')
    except ValueError:
        print("Enter valid marks...")
        return 

def view():
    for row in ws.iter_rows(min_row=2, values_only=True):
        cprint(f"{row[0]}: {row[1]}, Grade: {row[3]} ", 'green', attrs=['bold'])

def delete():   
    usn = input("Enter the USN of the student to delete: ")
    for row in ws.iter_rows(min_row=2):
        if row[0].value == usn:
            ws.delete_rows(row[0].row)
            wb.save('students.xlsx')
            cprint("Student deleted successfully.", 'red', attrs=['bold'])
            return
    print("Student not found.")

def edit():
    usn = input("Enter the USN of the student to edit: ")
    for row in ws.iter_rows(min_row=2):
        if row[0].value == usn:
            name = input(colored("Enter the new name of the student (blank for no change): ", 'cyan', attrs=['bold']))
            age = input(colored("Enter the new age of the student (blank for no change): ", 'cyan', attrs=['bold']))
            grade = input(colored("Enter the new grade of the student (blank for no change): ", 'cyan', attrs=['bold']))
            sub = input(colored("Enter the new marks for subjects 1-3 inorder separated by spaces (blank for no change): ", 'cyan', attrs=['bold']))
            if name:
                row[1].value = name
            if age:
                row[2].value = age
            if grade:
                row[3].value = grade
            if sub:
                marks = sub.split()
                if len(marks) != 3:
                    print("Enter marks for 3 subjects...")
                    return
                row[4].value = marks[0]
                row[5].value = marks[1]
                row[6].value = marks[2]
                row[7].value = sum(map(int, marks))
                row[8].value = sum(map(int, marks))/3
            wb.save('students.xlsx')
            print("Student edited successfully.")
            return
    cprint("Student not found.", 'red', attrs=['bold'])

def main():
    cprint("Student Management System".center(50, '-'), 'cyan', attrs=['bold'])
    while True:
        choice = input("Enter your choice:\n1.Create student\n2.View students\n3.Delete student\n4.Edit student\n5.Exit\n").strip()
        match choice:   
            case '1':                
                create()
            case '2':                
                view()
            case '3':                
                delete()
            case '4':                
                edit()
            case '5':
                break
            case _:
                print("Invalid choice...")             
    wb.save('students.xlsx')

if __name__ == "__main__":    main()    
