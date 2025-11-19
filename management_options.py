from helpers import string_input, number_input, menu_options, generate_ID

def student_management (list_name) :
    follow_answer_option = True
    while follow_answer_option:
        answer_option = menu_options("student")
        if answer_option == 1 :
            personal_info = {
                "ID" : generate_ID(),
                "name" : string_input("name"),
                "age" : number_input("age"),
                "address" : string_input("address: "),
            }
            list_name.append(personal_info)
        elif answer_option == 2 :
            print(list_name)
        elif answer_option == 3 :
            student_ID = float(string_input("student ID"))
            for student in list_name:
                if student["ID"] == student_ID:
                    print(f"From show student by id{student_ID}")
        elif answer_option == 4 :
            student_ID = float(string_input("student ID"))
            for student in list_name:
                if student["ID"] == student_ID:
                    print(list_name)
                    list_name.remove(student)
                    print(list_name)
        elif answer_option == 5 :
            follow_answer_option = False
    return list_name

def subject_management (list_name) :
    follow_answer_option = True
    while follow_answer_option:
        answer_option = menu_options("subject")
        if answer_option == 1 :
            subject_info = {
                "ID" : generate_ID(),
                "subject" : string_input("subject"),
                "list_name" : number_input("list_name"),
                "teacher" : string_input("teacher: "),
            }
            list_name.append(subject_info)
        elif answer_option == 2 :
            print(list_name)
        elif answer_option == 3 :
            subject_ID = float(string_input("subject ID"))
            for subject in list_name:
                if subject["ID"] == subject_ID:
                    print(f"From show subject by id{subject_ID}")
        elif answer_option == 4 :
            subject_ID = float(string_input("subject ID"))
            for subject in list_name:
                if subject["ID"] == subject_ID:
                    print(list_name)
                    list_name.remove(subject)
                    print(list_name)
        elif answer_option == 5 :
            follow_answer_option = False
    return list_name
