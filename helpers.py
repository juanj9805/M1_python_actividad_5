import uuid

def principal_menu_input () :
    answer_principal_menu = int(input(
    "Choose one option: \n"
    "1- Students management: \n"
    "2- Subjects management: \n"
    "3- Assignments (Students - Subjects): \n"
    "4- Notes and grades: \n"
    "5- Reports and statistics: \n"
    "6- Do you want to exit: \n"
    ))
    return answer_principal_menu

def string_input (noun) :
    user_answer_string = input(f"Enter the {noun}: ")
    return user_answer_string

def number_input (quantity_items) :
    user_answer_number = int(input(f"How many {quantity_items}, Do you want to register: "))
    return user_answer_number

def generate_ID () : 
    ID = str(uuid.uuid4())
    return ID

# def number_input(noun):
#     return int(input(f"Enter the {noun}: "))

def menu_options (name) :
    user_answer = int(input(
        "Choose one option: \n"
        f"1- Register {name}: \n"
        f"2- Show all {name}: \n"
        f"3- Show {name} by ID: \n"
        f"4- Remove {name} by ID: \n"
        f"5- Go back to the principal menu: \n"
        ))
    return user_answer