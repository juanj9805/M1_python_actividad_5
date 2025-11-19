from helpers import string_input, number_input, menu_options, principal_menu_input
from management_options import student_management, subject_management

def system_management (answer) :
    students = [
        {'ID': "075535a6-75b0-4d27-afbf-89a051d7d79f", 'name': 'isa', 'age': 32, 'address': 'cll 32 1'}
        ]
    subjects = [
        {'ID': "075535a6-75b0-4d27-afbf-89a051d7d80f", 'subject': 'eng', 'list_name': 1, 'teacher': 'tom'},
        {'ID': "075535a6-75b0-4d27-afbf-89a051d7d81f", 'subject': 'mat', 'list_name': 2, 'teacher': 'isa'},
        {'ID': "075535a6-75b0-4d27-afbf-89a051d7d82f", 'subject': 'soc', 'list_name': 3, 'teacher': 'juan'},
        {'ID': "075535a6-75b0-4d27-afbf-89a051d7d83f", 'subject': 'tec', 'list_name': 4, 'teacher': 'ana'}
        ]
    follow_principal_menu = True
    while follow_principal_menu :   
        if answer == 1 :
            student_management(students)
        elif answer == 2 :
            subject_management(subjects)
        elif answer == 3 :
            answer_option = menu_options("assign subject ")
            if answer_option == 1 :
                personal_info = {
                    "ID" : time.time(),
                    "name" : string_input("name"),
                    "age" : number_input("age"),
                    "address" : string_input("address: "),
                }
                students.append(personal_info)
            print("assignment")
        elif answer == 4 :
            answer_option = menu_options("grades")
            if answer_option == 1 :
                personal_info = {
                    "ID" : time.time(),
                    "name" : string_input("name"),
                    "age" : number_input("age"),
                    "address" : string_input("address: "),
                }
                students.append(personal_info)
            print("assignment")
        elif answer == 5 :
            answer_option = menu_options("statistics")
            if answer_option == 1 :
                personal_info = {
                    "ID" : time.time(),
                    "name" : string_input("name"),
                    "age" : number_input("age"),
                    "address" : string_input("address: "),
                }
                students.append(personal_info)
            print("assignment")
        elif answer == 6 :
            follow_principal_menu = False
    return [students,subjects]

system_management(principal_menu_input())