# ------------------------------------------------------------------------------------------ #
# Title: Assignment06_Starter
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   TCoutermarsh, 2/27/2026, Created Script
#   <Your Name Here>,<Date>,<Activity>
# ------------------------------------------------------------------------------------------ #
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
# Define the Data Constants
# FILE_NAME: str = "Enrollments.csv"
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.

class FileProcessor:
    """
    A collection of functions for reading data from a JSON file
    """

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """
        Read data from a JSON file
        """

        try:
            file = open(file_name, "r")
            student_data = json.load(file)
            file.close()
        except Exception as e:
            IO.output_error_messages("Error: Problem reading the file.", e)
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """
        Write data from a JSON file
        """

        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=2)
            file.close()
            print("Data successfully saved to file.")
        except Exception as e:
            IO.output_error_messages("Error: Problem writing to the file.", e)

class IO:
    """
    A collection of input and output functions
    """

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """
        Display custom error message
        """

        print(message)
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error.__doc__)
            print(error.__str__())

    @staticmethod
    def input_menu_choice():
        """
        Gets the menu choice from the user.
        """

        menu_choice = input("What would you like to do: ")
        return menu_choice

    @staticmethod
    def output_menu(menu: str):
        """
        Display Menu Choice
        """

        print(MENU)

    @staticmethod
    def output_student_courses(student_data: list):
        """
        Display Student Data
        """

        print("-" * 50)
        for student in student_data:
            print(f'Student {student["FirstName"]} '
                  f'{student["LastName"]} is enrolled in {student["CourseName"]}')
        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):
        """
        Get Student Data inputs
        """

        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")

            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")

            course_name = input("Please enter the name of the course: ")

            student = {"FirstName": student_first_name,
                       "LastName": student_last_name,
                       "CourseName": course_name}

            student_data.append(student)
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")
        except ValueError as e:
            IO.output_error_messages("Error: Incorrect value entered.", e)
        except Exception as e:
            IO.output_error_messages("Error: There was a problem with your entered data.", e)
        return student_data

# When the program starts, read the file data into a list of lists (table)
# Extract the data from the file

students = FileProcessor.read_data_from_file(FILE_NAME, students)

while True:

    IO.output_menu(MENU)
    menu_choice = IO.input_menu_choice()

    if menu_choice == "1":
        students = IO.input_student_data(students)

    elif menu_choice == "2":
        IO.output_student_courses(students)

    elif menu_choice == "3":
        FileProcessor.write_data_to_file(FILE_NAME, students)
        IO.output_student_courses(students)

    elif menu_choice == "4":
        break

    else:
        print("Please select option 1, 2, 3, or 4.")

print("Program Ended")



