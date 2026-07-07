def main_user_input():
    while True:
        try:
            user = int(input("Enter Your Choice  : "))
            if 0<user<=5:
                return user
            else:
                print("Please Enter Between 1-5!")
        except ValueError:
            print("Please Enter Numeric Value!")
            
def book_user_input():
    while True:
        try:
            user = int(input("Enter Your Choice  : "))
            if 0<user<=6:
                return user
            else:
                print("Please Enter Between 1-6!")
        except ValueError:
            print("Please Enter Numeric Value!")


    
    
def book_id_input():
    while True:
        try:
            return int(input("Enter Book Id : "))
        except ValueError:
            print("Book Id Have Only Numeber`s Not Alphabet!")


def title_input():
    return input("Enter The Title Of Book : ").lower()

def author_input():
    return input("Enter Author Name : ")

def member_id_input():
    while True:
        try:
            return int(input("Enter Member Id (Only Numbers Is Allowed) : "))
        except ValueError:
            print("Please Enter Correct Id (Only Number`s Is Allow!)")


def name_input():
    return input("Enter Your Name : ").lower()

def total_copies_input():
    while True:
        try:
            user = int(input("Enter Total Copies Of Book : "))
            if user<=0:
                print("Please Enter Valid Number ❌")
            else:
                return user
        except ValueError:
            print("Please Enter Valid Copies ❌")

def available_copies_input():
    while True:
        try:
            user = int(input("Enter Available Copies Of Book : "))
            if user<=0:
                print("Please Enter Valid Number ❌")
            else:
                return user
        except ValueError:
            print("Please Enter Valid Copies ❌")
            
def student_name_input():
    while True:
        user = input("Enter Student Name : ").strip()
        if user == "":
            print("Name Should Not Be Blank ❌")
            continue
        else:
            return user.lower()
        
def student_id_input():
    while True:
        try:
            user = int(input("Enter Student Id No.  : "))
            if user<0:
                print("Please Enter Valid Number ❌")
            else:
                return user
        except ValueError:
            print("Student Id Only In Numbers ❌")
            
def age_input():
    while True:
        try:
            user = int(input("Enter Student Age : "))
            if user <8:
                print("Only 8+ Ages Student Are Allowed ❌")
            elif user>130:
                print("Please Enter Valid Age ❌")
            else:
                return user
        except ValueError:
            print("Plese Enter Valid Age ❌")
            
            
def faculty_name_input():
    while True:
        user = input("Enter Member Name : ").strip()
        if user == "":
            print("Name Should Not Be Blank ❌")
            continue
        else:
            return user.lower()
        
def faculty_id_input():
    while True:
        try:
            user = int(input("Enter Member Id No.  : "))
            if user<0:
                print("Please Enter Valid Number ❌")
            else:
                return user
        except ValueError:
            print("Member Id Only In Numbers ❌")
            
def issued_books_input():
    while True:
        try:
            user = int(input("Enter No. Of Issued Books : "))
            if user<=0:
                print("Please Enter Valid Number ❌")
            else:
                return user
        except ValueError:
            print("Please Enter Valid Numbers ❌")
           
def one_two_input():
    while True:
        try:
            user = int(input("Enter Your Choice  : "))
            if 0<user<=2:
                return user
            else:
                print("Please Enter Between 1-2!")
        except ValueError:
            print("Please Enter Numeric Value!")
 
def faculty_type():
    while True:
        print("1. Student\n2. Member")
        user_num = one_two_input()
        if user_num == 1:
            return "Student"
        else:
            return "Member"