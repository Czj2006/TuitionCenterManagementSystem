import datetime
from os import access
today = datetime.date.today()

def subjectfunc(subject_identifier):
    """
    Look up subject by number or name, with additional validation and formatting.
    
    Args:
        subject_identifier: Either a subject number (str/int) or subject name (str)
    
    Returns:
        str: The corresponding subject name or number
        None: If input is invalid
        tuple: (number, name) if input is 'all'
    """
    # Primary mapping (number to name)
    number_to_name = {
        1: "Malay language",
        2: "English language",
        3: "History",
        4: "Mathematics",
        5: "Islamic Studies",
        6: "Moral Education",
        7: "Science",
        8: "Additional Mathematics",
        9: "Physics",
        10: "Chemistry",
        11: "Biology",
        12: "Chinese language",
        13: "Tamil language",
        14: "Principles of Accounting",
        15: "Economics"
    }
    
    # Create reverse mapping automatically
    name_to_number = {v: k for k, v in number_to_name.items()}
    
    # Special case: return all subjects
    if subject_identifier == 'all':
        return [(num, name) for num, name in number_to_name.items()]
    
    # Try number lookup
    try:
        num = int(subject_identifier)
        return number_to_name.get(num)
    except (ValueError, TypeError):
        pass
    
    # Try name lookup
    return name_to_number.get(subject_identifier)

def dayfunc(day_identifier):
    """
    Look up day by number or name, with bidirectional mapping.
    
    Args:
        day_identifier: Either a day number (str/int) or day name (str)
    
    Returns:
        str: Day name if input was a number
        int: Day number if input was a name
        list: (number, name) tuples if input is 'all'
        None: If input is invalid
    """
    # Primary mapping (number to name)
    number_to_day = {
        1: "Monday",
        2: "Tuesday", 
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }
    
    # Create reverse mapping automatically
    day_to_number = {v: k for k, v in number_to_day.items()}
    
    # Special case: return all days
    if day_identifier == 'all':
        return [(num, day) for num, day in number_to_day.items()]
    
    # Try number lookup
    try:
        num = int(day_identifier)
        return number_to_day.get(num)
    except (ValueError, TypeError):
        pass
    
    # Try name lookup (case-insensitive)
    day_key = day_identifier.title() if isinstance(day_identifier, str) else day_identifier
    return day_to_number.get(day_key)




def Load_Users():
    users = {}
    try:
        with open("Users.txt", "r") as file:
            for line in file:
                fields = line.strip().split(",")
                if len(fields) != 5:
                    continue
                username, password, name, contact, role = fields
                users[username] = (password, name, contact, role)
    except FileNotFoundError:
        print("Error: Users.txt not found!")
    return users


def Login(users):
    print('Welcome to Brilliant Tuition Centre(BTC). Please login your account.')
    attempts = 3
    while attempts > 0:
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()
        if username not in users:
            attempts -= 1
            print(f"Username not found. {attempts} more attempts left.")
        elif users[username][0] != password:
            attempts -= 1
            print(f"Incorrect password. {attempts} more attempts left.")
        else:
            name = users[username][1]
            contact = users[username][2]
            role = users[username][3]
            print("Login successful.")
            return role, username, name, contact

    print("Too many failed attempts. Please try again later.")
    return None, None, None, None


def Menu(role, username, name, contact):
    if role and username:
        print(f"Welcome {name} ({role})\nContact: {contact}\n")
    if role == "Admin":
        Admin_Panel()
    elif role == "Receptionist":
        Receptionist_Panel()
    elif role == "Tutor":
        Tutor_Panel(username)
    elif role == "Student":
        Student_Panel()
    else:
        print("Invalid role exiting program")
        return


def Admin_Panel():
    while True:
        print(
            "\n1. Register Tutor\n2. Delete Tutor\n3. Register Receptionist\n4. Delete Receptionist\n5. View Monthly Income Report\n6. View Student Report\n7. Update Profile\n8. Logout\n"
        )
        Choice = input("Enter choice: ")
        if Choice == "1":
            Register_Tutor()
        elif Choice == "2":
            Delete_Tutor()
        elif Choice == "3":
            Register_Receptionist()
        elif Choice == "4":
            Delete_Receptionist()
        elif Choice == "5":
            View_Income()
        elif Choice == "6":
            view_report()
        elif Choice == "7":
            Update_Profile(username)
        elif Choice == "8":
            print("Logout Sucessfully\n")
            Login(users)
            break
            
        else:
            print("Invalid choice! Please enter a number between 1 and 8.\n")


def Register_Tutor():
    print("Register a New Tutor\n")
    confirm = 'n'
    subject_result = None
    New_Tutor_Subject = None
    New_Tutor_Level = None
    New_Tutor_Username = None
    no=0
    while confirm.lower() == 'n':

        while no == 0:
            New_Tutor_Username = input("Enter a new username for new tutor: ").strip()
            username_exists = False 
    
            with open("Users.txt", "r") as file:
                users = file.readlines()
                for user in users:
                    if user.strip().split(",")[0] == New_Tutor_Username:
                        print("Username already exists. Please try again.")
                        username_exists = True
                        break 
        
       
                if not username_exists:
                    no = 1

        New_Tutor_Password = input(
            "Enter a new password for new tutor: ").strip()
        New_Tutor_Name = input("Enter new tutor name: ").strip().replace(
            ",", "")
        New_Tutor_Contact = input("Enter new tutor contact number: ").strip()

        while subject_result is None:
            New_Tutor_Subject_No = input(
                "Enter new tutor teaching subject: \n1. Malay language\n2. English language\n3. History\n4. Mathematics\n5. Islamic Studies\n"
                "6. Moral Education\n7. Science\n8. Additional Mathematics\n9. Physics\n10. Chemistry\n11. Biology\n12. Chinese language\n"
                "13. Tamil language\n14. Principles of Accounting\n15. Economics\n"
            ).strip()
            subject_result = subjectfunc(New_Tutor_Subject_No)
            if subject_result is not None:
                New_Tutor_Subject = subject_result
            else:
                print("Invalid subject number, please try again.")


        while no==1:
            New_Tutor_Level1 = input("Enter new tutor teaching from form (1-5): ").strip()
            if New_Tutor_Level1 in ["1","2","3","4","5"]:
                no=0
            else:
                print("Invalid level number, please try again.")
        while no==0:
            New_Tutor_Level2 = input("to form (1-5): ").strip()
            if New_Tutor_Level2 in ["1","2","3","4","5"]:
                no=1
            else:
                print("Invalid level number, please try again.")


        print("Tutor Username:", New_Tutor_Username, "\nTutor Password:",
              New_Tutor_Password, "\nTutor Name:", New_Tutor_Name,
              "\nTutor Contact:", New_Tutor_Contact, "\nTutor Subject:",
              New_Tutor_Subject, "\nTutor Level:", f'{New_Tutor_Level1}to{New_Tutor_Level2}')

        confirm = input(
            "Are you sure you want to register this tutor and the information is correct? (Y/N)"
        ).strip()
        if confirm.lower() == 'y':
            try:
                with open("Tutors.txt", "a") as tutors_file:
                    tutors_file.write(
                        f"{New_Tutor_Username},{New_Tutor_Name},{New_Tutor_Contact},{New_Tutor_Subject},{New_Tutor_Level1},{New_Tutor_Level2}\n"
                    )
                    print("New Tutor Registered\n")
            except FileNotFoundError:
                print("Error: Tutors.txt file not found!")

            try:
                with open("Users.txt", "a") as users_file:
                    users_file.write(
                        f"{New_Tutor_Username},{New_Tutor_Password},{New_Tutor_Name},{New_Tutor_Contact},Tutor\n"
                    )
            except FileNotFoundError:
                print("Error: Users.txt file not found!")
                return
        elif confirm.lower() == 'n':
            print("Please re-enter the information")
        else:
            print("Invalid input")
            confirm = 'n'


def Delete_Tutor():
    print("Delete a Tutor\n")
    tutor_username = input("Enter tutor username to delete: ")
    try:
        with open("Tutors.txt", "r") as file:
            tutors = file.readlines()
        with open("Tutors.txt", "w") as file:
            for tutor in tutors:
                if tutor.strip().split(",")[0] != tutor_username:
                    file.write(tutor)
        print("")
    except FileNotFoundError:
        print("Error: Tutors.txt file not found!")

    try:
        with open("Users.txt", "r") as file:
            users = file.readlines()
        with open("Users.txt", "w") as file:
            for user in users:
                if user.strip().split(",")[0] != tutor_username:
                    file.write(user)
        print(f"Tutor {tutor_username} deleted successfully.")
    except FileNotFoundError:
        print("Error: Users.txt file not found!")


def Register_Receptionist():
   print("Register a Receptionist\n")
   confirm = 'n'
   no = 0
   while confirm.lower() == 'n':
    while no == 0:
            New_Receptionist_Username = input("Enter a new username for new receptionist: ").strip()
            username_exists = False 
    
            with open("Users.txt", "r") as file:
                users = file.readlines()
                for user in users:
                    if user.strip().split(",")[0] == New_Receptionist_Username:
                        print("Username already exists. Please try again.")
                        username_exists = True
                        break 
        
       
                if not username_exists:
                    no = 1
    New_Receptionist_Password = input(
        "Enter a new password for new receptionist: ").strip()
    New_Receptionist_Name = input("Enter new receptionist name: ").strip()
    New_Receptionist_Contact = input(
        "Enter new receptionist contact number: ").strip()
    confirm = input(
            "Are you sure you want to register this tutor and the information is correct? (Y/N)"
        ).strip()
    if confirm.lower() == 'y':
     try:
        with open("Receptionist.txt", "a") as file:  # Add to Receptionist.txt
            file.write(
                f"{New_Receptionist_Username},{New_Receptionist_Name},{New_Receptionist_Contact}\n"
            )
            print("New Receptionist Registered\n")
     except FileNotFoundError:
        print("Error: Receptionist.txt file not found!")

     try:
        with open("Users.txt", "a") as file:  # Add to Users.txt
            file.write(
                f"{New_Receptionist_Username},{New_Receptionist_Password},{New_Receptionist_Name},{New_Receptionist_Contact},Receptionist\n"
            )
            # print("Receptionist added to Users.txt")
     except FileNotFoundError:
        print("Error: Users.txt file not found!")
    elif confirm.lower() == 'n':
            print("Please re-enter the information")
    else:
            print("Invalid input")
            confirm = 'n'


def Delete_Receptionist():
    print("Delete a Receptionist\n")
    Receptionist_username = input("Enter receptionist username to delete: ")
    try:
        with open("Receptionist.txt", "r") as file:
            tutors = file.readlines()
        with open("Receptionist.txt", "w") as file:
            for tutor in tutors:
                if tutor.strip().split(",")[1] != Receptionist_username:
                    file.write(tutor)
        print("")
    except FileNotFoundError:
        print("Error: Receptionist.txt file not found!")

    try:
        with open("Users.txt", "r") as file:
            users = file.readlines()
        with open("Users.txt", "w") as file:
            for user in users:
                if user.strip().split(",")[0] != Receptionist_username:
                    file.write(user)

        print(f"Receptionist {Receptionist_username} deleted successfully.")
    except FileNotFoundError:
        print("Users.txt file not found!")


from datetime import datetime

def View_Income():
    today = datetime.now()
    print("View Monthly Income Report\n")
    
    while True:
        month = input("Enter month (1-12): ").strip()
        try:
            month = int(month)
            if 1 <= month <= 12:
                if month > today.month:
                    print("Cannot view income for future months.")
                    continue
                
                # Initialize counters
                amount = 0.0
                subjects_count = {
                    "Malay language": 0,
                    "English language": 0,
                    "History": 0,
                    "Mathematics": 0,
                    "Islamic Studies": 0,
                    "Moral Education": 0,
                    "Science": 0,
                    "Additional Mathematics": 0,
                    "Physics": 0,
                    "Chemistry": 0,
                    "Biology": 0,
                    "Chinese language": 0,
                    "Tamil language": 0,
                    "Principles of Accounting": 0,
                    "Economics": 0
                }
                forms_count = {f"Form {i}": 0 for i in range(1, 5)}
                
                try:
                    with open("income.txt", "r") as file:
                        for line in file:
                            data = line.strip().split(",")
                            if len(data) >= 8 and int(data[0]) == month and data[1] == str(today.year):
                                try:
                                    amount += float(data[4])
                                    subjects = data[7:]
                                    
                                    # Count each subject occurrence
                                    for subject in subjects:
                                        subject = subject.strip()
                                        if subject in subjects_count:
                                            subjects_count[subject] += 1
                                    
                                    # Count forms
                                    form = data[3].strip()
                                    for form_num in range(1, 5):
                                        if str(form_num) in form:
                                            forms_count[f"Form {form_num}"] += 1
                                            break
                                
                                except (ValueError, IndexError):
                                    continue
                    
                    # Display results
                    print(f"\nTotal income for {month}/{today.year}: RM{amount:.2f}")
                    
                    print("\nSubjects Enrollment:")
                    for subject, count in subjects_count.items():
                        if count > 0:
                            print(f"{subject}: {count} students")
                    
                    print("\nForms Enrollment:")
                    for form, count in forms_count.items():
                        if count > 0:
                            print(f"{form}: {count} students")
                    
                    break
                
                except FileNotFoundError:
                    print("No income records found.")
                    break
            else:
                print("Please enter a valid month (1-12).")
        except ValueError:
            print("Invalid input. Please enter a number (1-12).")
    



  


def Update_Profile(username):
    print("Update Your Profile:")
    try:
        with open("Users.txt", "r") as file:
            users = file.readlines()

        Updated_Users = []
        Found = False

        for i, user in enumerate(users):
            data = user.strip().split(",")

            if data[0] == username:
                print(f"Current Password: {data[1]}")
                New_Password = input(
                    "Enter new password (Press Enter to keep the same): "
                ).strip() or data[1]
                print(f"Current Name: {data[2]}")
                New_Name = input(
                    "Enter new name (Press Enter to keep the same): ").strip(
                    ) or data[2]
                print(f"Contact Number: {data[3]}")
                New_Contact = input(
                    "Enter new contact number (Press Enter to keep the same): "
                ).strip() or data[3]

                Updated_Users.append(
                    f"{username},{New_Password},{New_Name},{New_Contact},{data[4]}\n"
                )
                Found = True
            else:
                Updated_Users.append(user)
        if Found:
            with open("Users.txt", "w") as file:  # Update Users.txt file
                file.writelines(Updated_Users)
            print("Profile updated successfully!")
            return
        else:
            print("User ID not found!")

    except FileNotFoundError:
        print("Error: User file not found!")


def Receptionist_Panel():
    """
    Receptionist Panel Interface
    Provides a menu-driven interface for handling receptionist tasks such as student management, 
    payments, and profile updates. Loops until the user logs out.
    """
    while True:
        print(
            "1. Register Student & Enroll in Subjects\n2. Delete Student \n3. Update Subject Enrollment\n4. Accept Payment & Generate Receipt\n5. Update Profile\n6. View request\n7. Logout\n"
        )
        Choice = input("Enter choice: ")
        
        # Student Registration
        if Choice == "1":
            Register_Student()  # Calls function to register a new student and enroll in subjects
        
        # Student Deletion
        elif Choice == "2":
            Delete_Student()  # Calls function to permanently delete a student record
        
        # Subject Enrollment Update
        elif Choice == "3":
            Update_Subject()  # Calls function to modify a student's enrolled subjects
        
        # Payment Processing
        elif Choice == "4":
            Accept_Payment_and_Generate_Receipt()  # Processes payment and generates a transaction receipt
        
        # Profile Update
        elif Choice == "5":
            Update_Receptionist(username)  # Updates the logged-in receptionist's profile details
        
        # View Requests
        elif Choice == "6":
            view_request()  # Displays system/student requests (implementation details in view_request())
        
        # Logout
        elif Choice == "7":
            print("Logout Successfully\n")
            Login(users)  # Returns to login screen (assumes 'users' is predefined)
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 7.\n")


def Register_Student():
    print("Register Student\n")
    #SET variables
    confirm = 'n'
    subjects_str=[]
    no=0 #variable for make sure all step done
    while confirm.lower() == 'n':
        while no == 0:
            #Enter student's informations
            New_Student_Username = input("Enter a new username for new student: ").strip()
            username_exists = False 
    
            with open("Users.txt", "r") as file:
                users = file.readlines()
                for user in users:
                    if user.strip().split(",")[0] == New_Student_Username:
                        print("Username already exists. Please try again.")
                        username_exists = True
                        break 
        
       
                if not username_exists:
                    no = 1
        New_Student_Password = input(
            "Enter a new password for new student: ").strip()
        New_Student_Name = input("Enter new student name: ").strip()
        New_Student_Contact = input(
            "Enter new student contact number: ").strip()

        while no==1:
  
                    Level = input("Enter new student form (1-5): ").strip()
                    if Level in ["1","2","3","4","5"]:
                        no=0
                    else:
                        print("Invalid level number, please try again.")
        print(
            "1. Malay language\n2. English language\n3. History\n4. Mathematics\n5. Islamic Studies\n"
            "6. Moral Education\n7. Science\n8. Additional Mathematics\n9. Physics\n10. Chemistry\n11. Biology\n12. Chinese language\n"
            "13. Tamil language\n14. Principles of Accounting\n15. Economics\n"
        )

        subjects = []
        while True:
            New_Student_Subject_No = input(
                "Enter new student subject (or type 'exit' to finish): "
            ).strip()

            if New_Student_Subject_No.lower() == "exit":
                break

            subject_result = subjectfunc(New_Student_Subject_No)
            if subject_result is not None:
                if subject_result in subjects:
                    print(
                        f"The subject '{subject_result}' is already added. Please select a different subject."
                    )
                else:
                    subjects.append(subject_result)
                    print(f"Added subject: {subject_result}")
            else:
                print("Invalid subject number, please try again.")

        subjects_str = ", ".join(subjects)

        print("\nStudent Information:")
        print("Username:", New_Student_Username)
        print("Password:", New_Student_Password)
        print("Name:", New_Student_Name)
        print("Contact:", New_Student_Contact)
        print("Form:", Level)
        print("Subjects:", subjects_str)
        #Confirm the information
        confirm = input(
            "Are you sure the information is correct? (Y/N): ").strip()

        if confirm.lower() == 'y':
            try:
                # Write student information to Students.txt
                with open("Students.txt", "a") as file:
                    file.write(
                        f"{New_Student_Username},{New_Student_Name},{New_Student_Contact},{Level},{subjects_str}\n"
                    )
                    print("New Student Registered\n")
            except FileNotFoundError:
                print("Error: Students.txt file not found!")

            try:
                # Write user information to Users.txt
                with open("Users.txt", "a") as file:
                    file.write(
                        f"{New_Student_Username},{New_Student_Password},{New_Student_Name},{New_Student_Contact},Student\n"
                    )
            except FileNotFoundError:
                print("Error: Users.txt file not found!")
            try:
                # Write payment information to Payments.txt
                with open("Payments.txt", "a") as file:
                    subjects_count = len(subjects)  
                    file.write(
                        f"{New_Student_Username},{subjects_count},{50 * subjects_count}"
                        f"{',x' * (today.month - 1)}"
                        f"{',0' * (13 - today.month)}, {today.year},active,{subjects_str}\n"
                    )
                
                print("New Student Registered\n")
            except FileNotFoundError:
                print("Error: Payments.txt file not found!")
        elif confirm.lower() == 'n':
            print("Please re-enter the information")
        else:
            print("Invalid input, please try again.")


def Delete_Student():
    """
    Delete a student from the system.
    Prompts for the student's username and confirms deletion.
    Updates the Students.txt, Payments.txt, Users.txt, Enrollments.txt, and Report.txt files accordingly.
    """
    new_record=0
    found=False
    print("Delete a Student:\n")
    # Prompt for student username
    Student_username = input("Enter student username to be deleted: ")
    try:
        with open("Students.txt", "r") as file:
            # Read all lines from the file
            students = file.readlines()
            for line in students:
                # Check if the username matches
                if line.strip().split(',')[0] == Student_username:
                    found=True
                    # Display student details
                    print("Student Username:",
                          line.strip().split(',')[0], '\nStudent Name:',
                          line.strip().split(',')[1],
                          '\nStudent Contact Number:',
                          line.strip().split(',')[2], '\nStudent Form:',
                          line.strip().split(',')[3], '\nStudent Subject:',
                          line.strip().split(',')[4:])
                    # Confirm deletion
                    confirm = input(
                        "\nAre you sure you want to delete this student? (Y/N): "
                    )
                    if confirm.lower() == "y":
                        # Delete student from Students.txt
                        with open("Students.txt", "r") as file:
                            students = file.readlines()

                        with open("Students.txt", "w") as file:
                            for line in students:
                                if line.strip().split(',')[0] != Student_username:
                                    file.write(line)
                        # Delete student from Payments.txt
                        with open("Payments.txt", "r") as file:
                            payments = file.readlines()

                        with open("Payments.txt", "w") as file:
                            for line in payments:
                                parts = [p.strip() for p in line.strip().split(',')]
        
                                if parts[0] == Student_username:

                                           updated_line = ','.join(parts[:16] + ['inactive']+parts[17:]) + '\n'
                                           file.write(updated_line)
                                else:
                                    file.write(line) 
                        # Delete student from Users.txt
                        with open("Users.txt", "r") as file:
                            users = file.readlines()

                        with open("Users.txt", "w") as file:
                            for line in users:
                                if line.strip().split(',')[0] != Student_username:
                                    file.write(line)
                        # Delete student from Enrollments.txt
                        with open("Enrollments.txt", "r") as file:
                            enrollments = file.readlines()

                        with open("Enrollments.txt", "w") as file:
                            for line in enrollments:
                                if line.strip().split(',')[0] != Student_username:
                                    file.write(line)
                        # Delete student from Report.txt
                        with open("Report.txt", "r") as file:
                            report = file.readlines()

                        with open("Report.txt", "w") as file:
                            for line in report:
                                if line.strip().split(',')[0] != Student_username:
                                    file.write(line)

                        print("Student deleted successfully.\n")
                        Receptionist_Panel()
                        return

                    # Confirm cancellation
                    elif confirm.lower() == "n":
                        print("Student not deleted.\n")
                        Receptionist_Panel()
                        return
                    # Invalid input
                    else:
                        print("Invalid input. Student deletion aborted.\n")
                        Receptionist_Panel()
                        return
        if found is False:
            print('Student not found.')
    except FileNotFoundError:
        print("Error: Students.txt file not found!\n")
        Receptionist_Panel()

def Update_Subject():
    """
    Update the subjects of a student.
    Prompts for the student's username and allows adding/removing subjects.
    Updates the Students.txt and Payments.txt files accordingly.
    """
    print("Update Subject Enrollment\n")
    # Prompt for student username
    Student_username = input("Enter student username to update subject enrollment: ").strip()
    
    try:
        # Read student data from Students.txt
        with open("Students.txt", "r") as file:
            students = file.readlines()
        
        found = False
        # Search for the student
        for i, line in enumerate(students):
            if line.strip().split(',')[0] == Student_username:
                found = True
                data = line.strip().split(',')
                student_str = data[:4]
                subjects_str = data[4:]
                
                # Display student details
                print("\nStudent Details:")
                print(f"Username: {student_str[0].strip()}")
                print(f"Name: {student_str[1].strip()}")
                print(f"Contact: {student_str[2].strip()}")
                print(f"Form: {student_str[3].strip()}")
                print("Current Subjects:", ", ".join([s.strip() for s in subjects_str]))
                
                # Confirm selected student
                confirm = input("\nUpdate this student's subjects? (Y/N): ").lower()
                if confirm != 'y':
                    print("Update cancelled.")
                    return
                
              
                while True:
                    # Display action menu
                    print("\nAction Menu:")
                    print("1. Add subject")
                    print("2. Remove subject")
                    print("3. Finish update")
                    
                    # Prompt for action
                    action = input("Enter choice (1-3): ").strip()
                    
                    if action == "1":
                        print("\nAvailable Subjects:")
                        all_subjects = [
                            "1. Malay language", "2. English language", "3. History",
                            "4. Mathematics", "5. Islamic Studies", "6. Moral Education",
                            "7. Science", "8. Additional Mathematics", "9. Physics",
                            "10. Chemistry", "11. Biology", "12. Chinese language",
                            "13. Tamil language", "14. Principles of Accounting", "15. Economics"
                        ]
                        print("\n".join(all_subjects))
                        
                        while True:
                            # Prompt for subject to add
                            subject_choice = input("\nEnter subject number to add (or 'done' to finish): ").strip()
                            if subject_choice.lower() == 'done':
                                break
                            
                            try:
                                # Validate subject number
                                subject_num = int(subject_choice)
                                if 1 <= subject_num <= 15:
                                    # Check if subject is already enrolled
                                    new_subject = subjectfunc(str(subject_num))
                                    if new_subject in subjects_str:
                                        print(f"{new_subject} is already enrolled!")
                                    else:
                                        # Add subject to list
                                        subjects_str.append(new_subject)
                                        print(f"Added {new_subject}")
                                else:
                                    print("Please enter a number between 1-15")
                            except ValueError:
                                print("Invalid input! Please enter a number or 'done'")
                    
                    elif action == "2":
                        # Check if there are subjects to remove
                        if not subjects_str:
                            print("No subjects to remove!")
                            continue
                        if isinstance(subjects_str, str):
                            subjects_str = [s.strip() for s in subjects_str.split(';')]
                        elif len(subjects_str) == 1 and ';' in subjects_str[0]:
                            subjects_str = [s.strip() for s in subjects_str[0].split(';')]
                        while True:
                            # Display current subjects
                            print("\nCurrent Subjects:")
                            for i, subject in enumerate(subjects_str, 1):
                                print(f"{i}. {subject}")

                            # Prompt for subject to remove
                            remove_choice = input("\nEnter subject number to remove (or 'done' to finish): ").strip()
    
                            if remove_choice.lower() == 'done':
                                break
    
                            try:
                                # Validate subject number
                                remove_num = int(remove_choice)
                                if 1 <= remove_num <= len(subjects_str):
                                    # Remove subject from list
                                    removed = subjects_str.pop(remove_num - 1)
                                    print(f"Removed: {removed}")
                                else:
                                    print(f"Please enter a number between 1-{len(subjects_str)}")
                            except ValueError:
                                print("Invalid input! Please enter a number or 'done'")
                    
                    elif action == "3":
                        break
                    
                    else:
                        print("Invalid choice! Please enter 1-3")

              
                # Update student record in Students.txt
                updated_line = ",".join(student_str + subjects_str) + "\n" 
                with open("Students.txt", "r") as file:
                    students_lines = file.readlines()
                with open("Students.txt", "w") as file:
                    for line in students_lines:
                        parts = line.strip().split(',')
                        if parts[0].strip() == Student_username.strip():
                            file.write(updated_line)  
                        else:
                            file.write(line)  
                subjects_count=len(subjects_str)
                from datetime import datetime
                today = datetime.now()
                subjects_count = len(subjects_str)
                # Update payment record in Payments.txt
                with open("Payments.txt", "r") as file:
                    payments=file.readlines()
                with open("Payments.txt", "w") as file:
                    record_updated = False
                    for line in payments:
                        parts = line.strip().split(',')
                        if parts[0] == Student_username and parts[16]=='active':
                               updated_parts = [Student_username,*parts[1:(2+today.month)],   *['x'] * (13-today.month),      str(today.year), 'last record',*parts[17:]]
                               file.write(','.join(updated_parts) + '\n')

                               record_updated = True
                        else:
                            file.write(line)
    
   
                if record_updated:
                       with open("Payments.txt", "a") as file:
                        file.write(
    f"{Student_username},{subjects_count},{50 * subjects_count}"
    f"{',x' * (today.month - 1)}"
    f"{',0' * (13 - today.month)},{today.year},active,"
    f"{', '.join(subjects_str).strip()}\n" 
)

                print("\nStudent record updated successfully!")
                return
        
        if not found:
            print(f"Student {Student_username} not found!")
    
    except FileNotFoundError:
        print("Error: Required file not found!")
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")
    
                       


def Accept_Payment_and_Generate_Receipt():
    """
    Accept payment from a student and generate a receipt.
    Prompts for the student's username and payment amount.
    Updates the Payments.txt file accordingly.
    """
    print("Accept Payment & Generate Receipt\n")
    Username = input("Enter student username: ").strip()
    amount=0
    pay=0
    no=0
    info=[]
    print("View Unpaid Fee Balance\n")
    # Check if the student exists in the Students.txt file
    with open("Students.txt", "r") as file:
            students = file.readlines()
            for line in students:
                if line.strip().split(',')[0] == Username:
               
                    print("Student Username:",
                          line.strip().split(',')[0], '\nStudent Name:',
                          line.strip().split(',')[1],
                          '\nStudent Contact Number:',
                          line.strip().split(',')[2], '\nStudent Form:',
                          line.strip().split(',')[3], '\nStudent Subject:',
                          line.strip().split(',')[4:])
    
    try:
        with open("Payments.txt", "r") as file:
            
            for line in file:
                paymentdata = line.strip().split(",")
                
                
                # Check if the line has enough data
                if len(paymentdata) >= 6:
                    # Unpack the payment data
                    [record_username, subjectsno, fee, jan, feb, mar, apr, may, jun,jul, aug, sep, octo, nov, dec, year, condition,subjects]= [
                        paymentdata[0].strip(), 
                        paymentdata[1].strip(), 
                        paymentdata[2].strip(),
                        paymentdata[3].strip(),
                        paymentdata[4].strip(), 
                        paymentdata[5].strip(),
                        paymentdata[6].strip(), 
                        paymentdata[7].strip(),
                        paymentdata[8].strip(), 
                        paymentdata[9].strip(),
                        paymentdata[10].strip(), 
                        paymentdata[11].strip(),
                        paymentdata[12].strip(), 
                        paymentdata[13].strip(),
                        paymentdata[14].strip(),
                        paymentdata[15].strip(),
                        paymentdata[16].strip(),
                        ' '.join(paymentdata[17:]).strip()
                    ]
                    
                    
                    # Check if the username matches
                    if record_username == Username:
                      
                        # Print the payment details
                        if jan == '0' and int(today.month)>=1:
                            print('Unpaid month:\n')
                            print(f"January {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if feb == '0'and int(today.month)>=2:
                            print('Unpaid month:\n')
                            print(f"February {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if mar == '0'and int(today.month)>=3:
                            print('Unpaid month:\n')
                            print(f"March {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if apr == '0'and int(today.month)>=4:
                            print('Unpaid month:\n')
                            print(f"April {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if may == '0'and int(today.month)>=5:
                            print('Unpaid month:\n')
                            print(f"May {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if jun == '0'and int(today.month)>=6:
                            print('Unpaid month:\n')
                            print(f"June {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if jul == '0'and int(today.month)>=7:
                            print('Unpaid month:\n')
                            print(f"July {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if aug == '0'and int(today.month)>=8:
                            print('Unpaid month:\n')
                            print(f"August {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if sep == '0'and int(today.month)>=9:
                            print('Unpaid month:\n')
                            print(f"September {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if octo == '0'and int(today.month)>=10:
                            print('Unpaid month:\n')
                            print(f"October {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if nov == '0'and int(today.month)>=11:
                            print('Unpaid month:\n')
                            print(f"November {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1
                        if dec == '0'and int(today.month)>=12:
                            print('Unpaid month:\n')
                            print(f"December {year}({fee},{subjectsno}subject(s):{subjects})")
                            amount= amount + float(fee)
                            no=no+1

            if True:
                print(f"\nTotal Unpaid Fees: RM{amount:.2f}")
            else:
                print("No matching unpaid records found for the provided details.")

    except FileNotFoundError:
        print("No payment records found. Please check with the receptionist.")

        # Prompt for payment confirmation
    pay = input("Is the student paying (Y/N): ").lower()


    while pay not in ('y', 'n'):
        print('Invalid input.\n')
        pay = input("Is the student paying (Y/N): ").lower()

    if pay == 'y':
        # print receipt
        print("Payment Accepted\n")
        ("\n" + "=" * 30)
        print("        PAYMENT RECEIPT       ")
        print("=" * 30)
        print(f"Student: {Username}")
  
        with open("Payments.txt", "r") as file:
            
            for line in file:
                paymentdata = line.strip().split(",")
                
                
                if len(paymentdata) >= 6:
                    # Unpack the payment data
                    [record_username, subjectsno, fee, jan, feb, mar, apr, may, jun,jul, aug, sep, octo, nov, dec, year, condition,subjects]= [
                        paymentdata[0].strip(), 
                        paymentdata[1].strip(), 
                        paymentdata[2].strip(),
                        paymentdata[3].strip(),
                        paymentdata[4].strip(), 
                        paymentdata[5].strip(),
                        paymentdata[6].strip(), 
                        paymentdata[7].strip(),
                        paymentdata[8].strip(), 
                        paymentdata[9].strip(),
                        paymentdata[10].strip(), 
                        paymentdata[11].strip(),
                        paymentdata[12].strip(), 
                        paymentdata[13].strip(),
                        paymentdata[14].strip(),
                        paymentdata[15].strip(),
                        paymentdata[16].strip(),
                        ' '.join(paymentdata[17:]).strip()
                    ]
                    
                    
                    if record_username == Username:
                        subjects = line.strip().split(',')[17:]
                        print('paid month:\n')
                        with open("Students.txt", "r") as file:
                            students = file.readlines()
                            for line in students:
                             if line.strip().split(',')[0] == Username:
                            # Display student payments details
                                 form=line.strip().split(',')[3]
                        if jan == '0' and int(today.month)>=1:
                            print(f"January {year}({fee},{subjectsno}subject(s):{subjects})")
                            # Update payment record in income.txt
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Jan,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if feb == '0'and int(today.month)>=2:
                            print(f"February {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Feb,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if mar == '0'and int(today.month)>=3:
                            print(f"March {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Mar,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if apr == '0'and int(today.month)>=4:
                            print(f"April {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Apr,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if may == '0'and int(today.month)>=5:
                            print(f"May {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},May,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if jun == '0'and int(today.month)>=6:
                            print(f"June {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Jun,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if jul == '0'and int(today.month)>=7:
                            print(f"July {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Jul,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if aug == '0'and int(today.month)>=8:
                            print(f"August {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Aug,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if sep == '0'and int(today.month)>=9:
                            print(f"September {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Sep,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if octo == '0'and int(today.month)>=10:
                            print(f"October {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Oct,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if nov == '0'and int(today.month)>=11:
                            print(f"November {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Nov,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1
                        if dec == '0'and int(today.month)>=12:
                            print(f"December {year}({fee},{subjectsno}subject(s):{subjects})")
                            with open("income.txt", "a") as file:
                                file.write(f"{today.month},{today.year},{Username},{form},{fee},Dec,{year},{','.join(subjects)}")
                                file.write('\n')
                            no=no+1

            if True:
                # Print the total amount paid
                print(f"\nTotal Paid Fees: RM{amount:.2f}")
            else:
                print("No matching unpaid records found for the provided details.")

                # Update payment record in Payments.txt
        with open("Payments.txt", "r") as file:
                                    payments = file.readlines()
        with open("Payments.txt", "w") as file:
                                        for line in payments:
                                         parts = line.strip().split(',')
                                         if parts[0] == Username:
                                           if parts[16]=='active':
                                               for i in range(3+today.month):
                                                if parts[i] == '0': 
                                                        parts[i] = '1'   

                                               updated_string = ','.join(parts) 
                                               file.write(updated_string + '\n') 
                                             
                                           if parts[16]=='last record':
                                             for i in range(len(parts)):
                                                if parts[i] == '0': 
                                                        parts[i] = '1'  

                                             updated_string = ','.join(parts) 
                                             file.write(updated_string + '\n') 
                                         else:
                                             file.write(line)

    else:
        print("Payment Denied\n")
        print("Receipt not generated.\n")
        return



               
                                   



def Update_Receptionist(username):
    """
    Update the profile of the logged-in receptionist.
    Prompts for new password, name, and contact number.
    Updates the Users.txt and Receptionist.txt files accordingly.
    """
    print("Update Your Profile: \n")

    new_name = None
    new_contact = None

    try:
        # Read user data from Users.txt
        with open("Users.txt", "r") as file:
            users = file.readlines()

        updated_users = []
        user_found = False

        for user in users:
            data = user.strip().split(",")

            if len(data) < 5:
                continue

            if data[0] == username:
                # Display current user information
                print(f"Current Password: {data[1]}")
                # Prompt for new password
                new_password = input(
                    "Enter new password (Press Enter to keep the same): "
                ).strip() or data[1]

                print(f"Current Name: {data[2]}")
                # Prompt for new name
                new_name = input(
                    "Enter new name (Press Enter to keep the same): ").strip(
                    ) or data[2]

                print(f"Contact Number: {data[3]}")
                # Prompt for new contact number
                new_contact = input(
                    "Enter new contact number (Press Enter to keep the same): "
                ).strip() or data[3]

                # Update user information
                updated_users.append(
                    f"{username},{new_password},{new_name},{new_contact},{data[4]}\n"
                )
                user_found = True
            else:
                updated_users.append(user)

        if user_found:
            # Write updated user information back to Users.txt
            with open("Users.txt", "w") as file:  
                file.writelines(updated_users)
        else:
            print("User ID not found in Users.txt!")

    except FileNotFoundError:
        print("Error: Users.txt file not found!")
        return

    try:
        # Read receptionist data from Receptionist.txt
        with open("Receptionist.txt", "r") as file:
            receptionists = file.readlines()# Reads all lines into list, including newline characters
        updated_receptionists = []  # Buffer for modified records
        receptionist_found = False  # Flag to track if target user was found


        for receptionist in receptionists:
            # Split the line into parts
            Data = receptionist.strip().split(",")

            if Data[0] == username:# 'username' must be defined in outer scope
            # WARNING: Overwrites all fields except username (could lose existing data)
                updated_receptionists.append(
                    f"{username},{new_name},{new_contact}\n")# 'new_name' and 'new_contact' must exist
                receptionist_found = True
            else:
                 # Preserve existing records unchanged
                updated_receptionists.append(receptionist)

         # Only write back if changes were made
        if receptionist_found:
            with open("Receptionist.txt",
                      "w") as file:  
                file.writelines(updated_receptionists)
            print("Profile updated successfully!\n")
        else:
            print("User ID not found in Receptionist.txt!")

    except FileNotFoundError:
        print("Error: Receptionist.txt file not found!")

def view_request():
  
    print("View Request\n")
    try:
        with open("Enrollments.txt", "r") as file:
            Enrollments = file.readlines()
        with open("Enrollments.txt", "w") as file:
            for lines in Enrollments:
              line = lines.strip().split(",")
              condition = line[3]
              if line[3] != 'rejected' and line[3] != 'accepted':
                print(line[0], 'requested to change ',line[1],' to ',line[2])
                # Prompt for acceptance
                access = input("Do you want to accept the request? (Y/N): ")
                if access.lower() == 'y':
                    # Update the enrollment status to accepted
                    condition ='accepted'
                    print("Request accepted")
                   
                elif access.lower() == 'n':
                    # Update the enrollment status to rejected
                    print("Request denied")
                    condition='rejected'
                   
                else:
                    # Invalid input
                        print("Invalid input")
                        condition='pending'
              
                        # Write the updated line to the file
              file.writelines(f"{line[0]},{line[1]},{line[2]},{condition}\n")
    except FileNotFoundError:
        print("Error: Enrollments.txt file not found!")


def Tutor_Panel(username):
    while True:
        print(
            "1. Add Class Information\n2. Update Class Information\n3. Delete Class Information\n4. View Enrolled Students\n5. Add Student Report\n6. View Student Report\n7. Update Profile\n8. Logout\n"
        )
        Choice = input("Enter your choice: ").strip()
        if Choice == "1":
            Add_Class(username)
        elif Choice == "2":
            Update_Class(username)
        elif Choice == "3":
            Delete_Class()
        elif Choice == "4":
            View_Students(username)
        elif Choice == "5":
            add_report(username)
        elif Choice == "6":
            view_report()
        elif Choice == "7":
            Update_Tutor(username)
        elif Choice == "8":
            print("Logout Sucessfully\n")
            Login(users)
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 8.\n")


def Add_Class(username):
    no=0
    print("Add a new class\n")
    while no == 0:
            Class_Id = input("Class ID: ").strip()
            username_exists = False 
    
            with open("Classes.txt", "r") as file:
                users = file.readlines()
                for user in users:
                    if user.strip().split(",")[0] == Class_Id:
                        print("Class ID already exists. Please try again.")
                        username_exists = True
                        break 
        
       
                if not username_exists:
                    no = 1
    with open("Users.txt", "r") as file:
        for line in file:
            Data= line.strip().split(",")
    with open("Tutors.txt", "r") as file:
        for line in file:
            Data = line.strip().split(",")
            if Data[0] == username:
                Subject = Data[3]
                break
    while no==1:
        Level = input("Class level form (1-5): ").strip()
        if Level in ["1","2","3","4","5"]:
            no=0
        else:
            print("Invalid level number, please try again.")
    while no==0:
        Dayno = input("Day (Enter number e.g., 1.Monday, 2.Tuesday): ").strip()
        if Dayno in ["1","2","3","4","5","6","7"]:
            Day= dayfunc(Dayno)
            no=1
        else:
            print("Invalid day number")
    Schedule = input("Schedule: ").strip()
    print( f"Class Id:{Class_Id}\n,Username:{username}\n,Subject:{Subject}\n,Form: Form {Level}\n,Day: {Day}\n,{Schedule}\n")
    try:
        with open("Classes.txt", "a") as file:  # Add to Classes.txt file
            file.write(
                f"{Class_Id},{username},{Subject},{Level},{Day},{Schedule}\n"
            )
            file.flush()
        print("\nNew class added\n")
    except FileNotFoundError:
        print("Error: Classes.txt file not found!")


def Update_Class(username):
    no=1
    print("\nUpdate Class\n")
    try:
        with open("Classes.txt", "r") as file:
            users = file.readlines()

        Confirmation = input("Enter the Class ID: ").strip()
        Updated_Class = []
        Found = False

        for user in users:
            data = user.strip().split(",")

            if data[0].strip() == Confirmation and data[1].strip() == username:
                
                while no==1:
                    print(f"Current Form: {data[3]}")
                    New_Form = input("Enter the form you want to switch to (1-5): ").strip()
                    if New_Form in ["1","2","3","4","5"]:
                        no=0
                    else:
                        print("Invalid level number, please try again.")
                while no==0:
                    print(f"Current Day: {data[4]}")
                    Dayno = input("Enter the day you want to switch to (Enter number e.g., 1.Monday, 2.Tuesday): ").strip()
                    if Dayno in ["1","2","3","4","5","6","7"]:
                        New_Day= dayfunc(Dayno)
                        no=1
                    else:
                        print("Invalid day number")

                print(f"Current Schedule: {data[5]}")
                New_Schedule = input(
                    "Enter the schedule you want to switch to (Press Enter to keep the same): "
                ).strip() or data[5]
                
                Updated_Class.append(
                    f"{data[0]},{username},{data[2]},{New_Form},{New_Day},{New_Schedule}\n"
                )
                Found = True
            else:
                Updated_Class.append(user)

        if Found:
            with open("Classes.txt", "w") as file:
                file.writelines(Updated_Class)
            print("Class updated successfully!\n")
        else:
            print("Class ID not found!")

    except FileNotFoundError:
        print("Error: Classes.txt file not found!")


def Delete_Class():
    print("Delete a class\n")
    Class_ID = input("Enter Class ID to delete: ").strip()

    try:
        with open("Classes.txt", "r") as file:
            classes = file.readlines()

        with open("Classes.txt", "w") as file:
            for class_data in classes:
                if class_data.strip().split(",")[0] != Class_ID:
                    file.write(class_data)

        print("Class deleted successfully.\n")

    except FileNotFoundError:
        print("Error: Classes.txt file not found!")

def View_Students(username):
    subject = None
    print("View Enrolled Students\n")
    try:
        with open("Tutors.txt", "r") as file:
            for line in file:
                Data = line.strip().split(",")
                if Data[0] == username:
                    subject = Data[3].strip()  # Ensure no leading/trailing spaces
                    break
            else:
                print("Tutor not found")
                return
    except FileNotFoundError:
        print("Error: Tutors.txt file not found!")
        return

    try:
        with open("Students.txt", "r") as file:
            found_students = False
            for line in file:
                student = line.strip().split(",")
                # Check if subject is in the student's enrolled subjects
                if subject in [s.strip() for s in student[4:9]]:  # Remove any extra spaces
                    print(f"{student[0]}, {student[1]}, {student[2]}, Form {student[3]}")
                    found_students = True

            if not found_students:
                print("No students enrolled in this subject.")
    except FileNotFoundError:
        print("Error: Students.txt file not found!")

def add_report(username):
    print("Record a Student Report\n")
    while True:
        student_username = input(
            "Enter student username (e.g., ST000): ").strip()
        with open("Users.txt", "r") as file:
            for line in file:
                Data= line.strip().split(",")
        with open("Tutors.txt", "r") as file:
            for line in file:
                Data = line.strip().split(",")
                if Data[0] == username:
                    student_subject = Data[3]
                    break
        while True:
            try:
                student_marks = int(input("Enter student marks (0-100): "))
                if 0 <= student_marks <= 100:
                    break
                else:
                    print("Marks should be between 0 and 100. Please try again.\n")
            except ValueError:
                print("Invalid input. Please enter a number between 0 and 100.\n")
        try:
            with open("Report.txt", "a") as file:  # Add to Report.txt file
                file.write(
                    f"{student_username},{student_subject},{student_marks}\n")
        except FileNotFoundError:
            print("Error: Report.txt file not found!")

        print(f"Student {student_username} report has been added.\n")
        break

def view_report():
    print("View Student Report\n")
    student_username = input("Enter student username (e.g., ST000): ")
    try:
        with open("Report.txt", "r") as file:
            for report in file:
                Data = [item.strip() for item in report.strip().split(",")]
                student_id, subject, marks = Data
                if student_username == student_id:
                    print(f"{student_id}, {subject}: {marks}")
                else:
                    print(f"No record found from student {student_username}")
    except FileNotFoundError:
        print("Error: Report.txt file not found!")


def Update_Tutor(username):
    print("Update Your Profile:")

    new_name = None
    new_contact = None

    try:
        with open("Users.txt", "r") as file:
            users = file.readlines()

        updated_users = []
        user_found = False

        for user in users:
            data = user.strip().split(",")

            if len(data) < 5:
                continue

            if data[0] == username:
                print(f"Current Password: {data[1]}")
                new_password = input(
                    "Enter new password (Press Enter to keep the same): "
                ).strip() or data[1]

                print(f"Current Name: {data[2]}")
                new_name = input(
                    "Enter new name (Press Enter to keep the same): ").strip(
                    ) or data[2]

                print(f"Contact Number: {data[3]}")
                new_contact = input(
                    "Enter new contact number (Press Enter to keep the same): "
                ).strip() or data[3]

                updated_users.append(
                    f"{username},{new_password},{new_name},{new_contact},{data[4]}\n"
                )
                user_found = True
            else:
                updated_users.append(user)

        if user_found:
            with open("Users.txt", "w") as file:  # Update Users.txt file
                file.writelines(updated_users)
        else:
            print("User ID not found in Users.txt!")

    except FileNotFoundError:
        print("Error: Users.txt file not found!")
        return

    try:
        with open("Tutors.txt", "r") as file:
            tutors = file.readlines()

        updated_tutors = []
        tutor_found = False

        for tutor in tutors:
            data = tutor.strip().split(",")

            if len(data) < 6:
                continue

            if data[0] == username:
                print(f"Current Teaching Subject: {data[3]}")
                new_subject = input(
                    "Enter new teaching subject (Press Enter to keep the same): "
                ).strip() or data[3]

                print(f"Current Teaching Form: {data[4]}")
                new_form = input(
                    "Enter new form (Press Enter to keep the same): ").strip(
                    ) or data[4]

                if data[5] in ["1","2","3","4","5","6","7"]:
                    Current_Day = dayfunc(data[5])
                else:
                    print("Invalid day number")
                
                print(f"Current Schedule: {Current_Day}")
                new_schedule = input(
                    "Enter new schedule (Press Enter to keep the same): "
                ).strip() or data[5]

                updated_tutors.append(
                    f"{username},{new_name},{new_contact},{new_subject},{new_form},{new_schedule}\n"
                )
                tutor_found = True
            else:
                updated_tutors.append(tutor)

        if tutor_found:
            with open("Tutors.txt", "w") as file:  # Update Tutors.txt file
                file.writelines(updated_tutors)
            print("Profile updated successfully!\n")
        else:
            print("User ID not found in Tutors.txt!")

    except FileNotFoundError:
        print("Error: Tutors.txt file not found!")

def Student_Panel():
    while True:
        print(
            "1. View Class Schedule\n2. Send Enrollment Change Request\n3. View Delete Pending Request\n4. View Payment Status\n5. View Report\n6. Update Profile\n7. Logout\n"
        )
        Choice = input("Enter your choice: ").strip()
        if Choice == "1":
            View_Schedule()
        elif Choice == "2":
            Send_Request(username)
        elif Choice == "3":
            View_Delete_Edit_Request(username)
        elif Choice == "4":
            View_Unpaid(username)
        elif Choice == "5":
            View_Student_Report(username)
        elif Choice == "6":
            Update_Student_Profile(username)
        elif Choice == "7":
            print("Logout Sucessfully\n")
            Login(users)
            break
            
        else:
            print("Invalid choice! Please enter a number between 1 and 7.\n")


def View_Schedule():
    form=None
    print("Class Schedule\n")
    fileCount = 0
    try:
        with open("Classes.txt", "r") as ClassFile:
            classes = ClassFile.readlines()
            fileCount += 1
    except FileNotFoundError:
        print("Error: Classes.txt file")
    try:
        with open("Students.txt", "r") as StudentFile:
            students = StudentFile.readlines()
            fileCount += 1
    except FileNotFoundError:
        print("Error: Students.txt file")
    if fileCount == 2:
     for line in students:
        student = line.strip().split(',')
        if len(student) > 3:
            form = student[3]
            subjects = student[4:]

        for line in classes:
            classData = line.strip().split(',')
            if form and classData[3] == form:
                    if classData [2] in subjects :
                        print("Class: "+classData[2]+" Form: "+classData[3]+" Day: "+classData[4]+" Time: "+classData[5])


def Send_Request(username):
    no=1
    print("Send Enrollment Change Request\n")

    try:
        with open("Students.txt", "r") as file:
            students = file.readlines()
            for line in students:
                if line.strip().split(',')[0] == username:
                    data = line.strip().split(',')
                    subjects_str = data[4:]
                    print("\nCurrent Subjects:")
                    for i, subject_str in enumerate(subjects_str, 1):
                        print(f"{i}. {subject_str}")
    except FileNotFoundError:
        print("Error: Students.txt file")
    while no==1:
        Contentno = int(input("Enter what subject you want to change(Enter number): ").strip())
        if 1<=Contentno<=len(subjects_str):
            Content = subjects_str[Contentno-1]
            no=0
        else:
            print("Invalid subject number, please try again.")

    while no==0:
        print(
            "1. Malay language\n2. English language\n3. History\n4. Mathematics\n5. Islamic Studies\n"
            "6. Moral Education\n7. Science\n8. Additional Mathematics\n9. Physics\n10. Chemistry\n11. Biology\n12. Chinese language\n"
            "13. Tamil language\n14. Principles of Accounting\n15. Economics\n"
        )
        New_Subject_No = input("Enter subject you want to change to(Enter number): ").strip()
        if New_Subject_No in ["1","2","3","4","5","6","7","8","9","10","11","12","13","14","15"]:
            New_Subject = subjectfunc(New_Subject_No)
            no=1
        else:
            print("Invalid subject number, please try again.")
    try:
        with open("Enrollments.txt",
                  "a") as file:  # Add to Enrollments.txt file
            file.write(f"{username},{Content},{New_Subject}, Pending\n")
            print(f"Request added succesfuly\n")
    except FileNotFoundError:
        print("Error: Enrollments.txt file not found!")


def View_Delete_Edit_Request(username):
    requests = []
    try:
        with open("Enrollments.txt", "r") as file:
            enrollment = file.readlines()
            for line in enrollment:
                if line.strip().split(',')[0] == username:
                    data = line.strip().split(',')
                    requests.append(data)
        if not requests:
            print("No pending enrollment change requests found.")
            return
    except FileNotFoundError:
        print("Error: Enrollments.txt file not found.")
        return

    action = input("Pending Enrollment Change Request.\n1.View\n2.Delete\n3.Exit\n")
    
    if action == "1":
        print("Viewing all pending requests:")
        for i, data in enumerate(requests, start=1):
            print(f"{i}. {data[0]} requested to change {data[1]} to {data[2]} (Condition: {data[3]})")
    elif action == "2":
        print("Select a request to delete:")
        for i, data in enumerate(requests, start=1):
            print(f"{i}. {data[0]} requested to change {data[1]} to {data[2]} (Condition: {data[3]})")
        request_number = int(input('Which request needs to be deleted? (Enter number)'))
        if 1 <= request_number <= len(requests):
            try:
                with open("Enrollments.txt", "r") as file:
                    enrollment = file.readlines()

                with open("Enrollments.txt", "w") as file:
                    for line in enrollment:
                        data = line.strip().split(',')
                        if data[0] == username and data[1] == requests[request_number - 1][1] and data[2] == requests[request_number - 1][2]:
                            continue
                        file.write(line)
                print(f"Request {request_number} deleted successfully.\n")
            except FileNotFoundError:
                print("Error: Enrollments.txt file not found!")
        else:
            print("Invalid request number, please try again.")
    elif action == "3":
        print("Exit")
    else:
        print("Invalid choice! Please enter a number between 1 and 3.\n")


def View_Unpaid(username):
    Username = username
    amount=0

    no=0

    print("View Unpaid Fee Balance\n")
    with open("Students.txt", "r") as file:
            students = file.readlines()
            for line in students:
                if line.strip().split(',')[0] == Username:
               
                    print("Student Username:",
                          line.strip().split(',')[0], '\nStudent Name:',
                          line.strip().split(',')[1],
                          '\nStudent Contact Number:',
                          line.strip().split(',')[2], '\nStudent Form:',
                          line.strip().split(',')[3], '\nStudent Subject:',
                          line.strip().split(',')[4:])
    
    try:
        with open("Payments.txt", "r") as file:
            
            for line in file:
                paymentdata = line.strip().split(",")
                
                
                if len(paymentdata) >= 6:
                    [record_username, subjectsno, fee, jan, feb, mar, apr, may, jun,jul, aug, sep, octo, nov, dec, year, condition]= [
                        paymentdata[0].strip(), 
                        paymentdata[1].strip(), 
                        paymentdata[2].strip(),
                        paymentdata[3].strip(),
                        paymentdata[4].strip(), 
                        paymentdata[5].strip(),
                        paymentdata[6].strip(), 
                        paymentdata[7].strip(),
                        paymentdata[8].strip(), 
                        paymentdata[9].strip(),
                        paymentdata[10].strip(), 
                        paymentdata[11].strip(),
                        paymentdata[12].strip(), 
                        paymentdata[13].strip(),
                        paymentdata[14].strip(),
                        paymentdata[15].strip(),
                        paymentdata[16].strip()
                    ]
                    
                    
                    if record_username == Username:

                        print('Unpaid month:\n')
                      
                        if jan == '0' and int(today.month)>=1:
                            print(f"January {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif feb == '0'and int(today.month)>=2:
                            print(f"February {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif mar == '0'and int(today.month)>=3:
                            print(f"March {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif apr == '0'and int(today.month)>=4:
                            print(f"April {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif may == '0'and int(today.month)>=5:
                            print(f"May {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif jun == '0'and int(today.month)>=6:
                            print(f"June {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif jul == '0'and int(today.month)>=7:
                            print(f"July {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif aug == '0'and int(today.month)>=8:
                            print(f"August {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif sep == '0'and int(today.month)>=9:
                            print(f"September {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif octo == '0'and int(today.month)>=10:
                            print(f"October {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif nov == '0'and int(today.month)>=11:
                            print(f"November {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1
                        elif dec == '0'and int(today.month)>=12:
                            print(f"December {year}({fee},{subjectsno}subject(s))")
                            amount= amount + float(fee)
                            no=no+1

            if True:
                print(f"\nTotal Unpaid Fees: RM{amount:.2f}")
            else:
                print("No matching unpaid records found for the provided details.")

    except FileNotFoundError:
        print("No payment records found. Please check with the receptionist.")


def View_Student_Report(username):
    print("View your report\n")
    found = False
    with open("Report.txt", "r") as file:
        for report in file:
            Data = [item.strip() for item in report.strip().split(",")]
            student_id, subject, marks = Data
            if username == Data[0]:
                print(f"{subject}: {marks}")
                print("\n")
                found = True
    if not found:
        print("Invalid username")


def Update_Student_Profile(username):
    print("Update Profile\n")
    new_level = None
    new_name = None
    new_contact = None

    try:
        with open("Users.txt", "r") as file:
            users = file.readlines()

        updated_users = []
        user_found = False

        for user in users:
            data = user.strip().split(",")

            if data[0] == username:
                print(f"Current Password: {data[1]}")
                new_password = input(
                    "Enter new password (Press Enter to keep the same): "
                ).strip() or data[1]

                print(f"Current Name: {data[2]}")
                new_name = input(
                    "Enter new name (Press Enter to keep the same): ").strip(
                    ) or data[2]

                print(f"Contact Number: {data[3]}")
                new_contact = input(
                    "Enter new contact number (Press Enter to keep the same): "
                ).strip() or data[3]


                updated_users.append(
                    f"{username},{new_password},{new_name},{new_contact},{data[4]}\n"
                )
                user_found = True
            else:
                updated_users.append(user)

        if user_found:
            with open("Users.txt", "w") as file:  # Update Users.txt file
                file.writelines(updated_users)
        else:
            print("User ID not found in Users.txt!")

    except FileNotFoundError:
        print("Error: Users.txt file not found!")
        return

    try:
        with open("Students.txt", "r") as file:
            students = file.readlines()

        updated_students = []
        student_found = False

        for student in students:
            Data = student.strip().split(",")

            if Data[0] == username:
                print(f"Current Level: {Data[3]}")
                new_level = input(
                    "Enter your new form (Press Enter to keep the same): "
                ).strip() or Data[3]
                updated_students.append(
                    f"{username},{new_name},{new_contact},{new_level},{','.join(item.strip() for item in Data[4:])}\n"
                )
                student_found = True
            else:
                updated_students.append(student)

        if student_found:
            with open("Students.txt", "w") as file:  # Update Students.txt file
                file.writelines(updated_students)
                print("Profile updated successfully!\n")
        else:
            print("User ID not found in Students.txt!")

    except FileNotFoundError:
        print("Error: Students.txt file not found!")

    


users = Load_Users()
if users:
    role, username, name, contact = Login(users)
    if role and username:
        Menu(role, username, name, contact)
    else:
        print("Exit")

