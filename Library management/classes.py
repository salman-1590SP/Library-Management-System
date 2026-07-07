from utility import *
class Book:
    def __init__(self,book_id,title,author,total_copies,available_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.__available_copies = available_copies
        
    def display(self):
        display = f"""
{50*"="}
{18*"-"} BOOK DETAILS {18*"-"}
{50*"="}
📗 Book Title                   :   {self.title} 
✍  Book Author                  :   {self.author}
📄 Book Total Copies            :   {self.total_copies}
📑 Available Copies             :   {self.__available_copies}
"""
        print(display)
        
        
class Faculty_member:
    def __init__(self,member_id,name,issued_books,type):
        self.member_id = member_id
        self.name = name
        self.issued_books = issued_books
        self.type = type
        
    
    def display_faculty(self):
        display = f"""

{50*"="}
{18*"-"} Faculty DETAILS {18*"-"}
{50*"="}
Member ID              :   {self.member_id} 
Member Name            :   {self.name}
Issued Books           :   {self.issued_books}
Faculty Type           :   {self.type}
"""
        print(display)

    
    
class Student_member:
    def __init__(self,student_id,name,age,type):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.type = type
    
    def display_faculty(self):
        display = f"""

{50*"="}
{18*"-"} Faculty DETAILS {18*"-"}
{50*"="}
Member ID              :   {self.student_id} 
Member Name            :   {self.name}
Faculty Type           :   {self.type}
"""
        print(display)

    

class Library:
    def __init__(self):
        self.books = {}
        self.member_details = {}
        book1 = Book(101,"python","salman",100,100,)   # testing data
        self.books[101] = book1
        book2 = Book(102,"Java","Sallu",100,100)       # testing data
        self.books[102] = book2
        book3 = Book(103,"HTML","Khan",100,100)        # testing data 
        self.books[103] = book3
        test1 = Faculty_member(501,"Salman",100,"Member")  #testing data
        self.member_details[501] = test1
        test2 = Faculty_member(502,"Salman",100,"Member")   #testing data
        self.member_details[502] = test2
        test3 = Faculty_member(503,"Salman",100,"Member")    #testing data
        self.member_details[503] = test3
        test4 = Faculty_member(504,"Salman",100,"Member")   #testing data
        self.member_details[504] = test4
        st1 = Student_member(301,"sallu",34,"Student")      #testing data
        self.member_details[st1.student_id] = st1
        
    def add_book(self):
        for_check = book_id_input()
        if for_check in self.books:
            print("This Book Id Already Exist ❌")
        
        else:
            book = Book(for_check,title_input(),author_input(),total_copies_input(),available_copies_input())
            self.books[book.book_id] = book
        
        
        
        
    def search_book(self):
        book_id_for_search = book_id_input()
        if book_id_for_search not in self.books:
            print("Book Not Found ❌")
        elif book_id_for_search in self.books:
            book = self.books[book_id_for_search]
            book.display()
        
        
        
    def view_all_books(self):
        count = 1
        for i in self.books:
            view_test = self.books[i]
            display = f"""
 ---------Book No.{count}-------------------
Book Id          : {i}
Book Title       : {view_test.title}
Book Author      : {view_test.author}
Total Copies     : {view_test.total_copies}
Available Copies : {view_test._Book__available_copies}
"""
            
            print(display)
            if count == 3:   # 3 means how many books you want to show in view all books
                break
            count += 1
            

    def update_book(self):
        print("\nEnter Your Book For Update")
        user_book_id_input = book_id_input()
        if user_book_id_input in self.books:
            book = self.books[user_book_id_input]
            print(f"\nOld Title is :  {book.title}")
            new_title = title_input()
            print(f"\nOld Author is :  {book.author}")
            new_author = author_input()
            book.title = new_title
            book.author = new_author
            
            print(book.title)
            print(book.author)
            print("\nUpdated Succesfully ✅")
        else:
            print("Book Not Found ❌")
            
    def delete_book(self):
        user_book_id_input = book_id_input()
        if user_book_id_input in self.books:
            del self.books[user_book_id_input]
            print("Book Deleted Succesfully ✅")
        else:
            print("Book Not Found ❌")
            
    def register_student(self):
        student = Student_member(student_id_input(),student_name_input(),age_input(),"Student")
        self.member_details[student.student_id] = student
        print(f"Student '{student.name}' Added Succesfully ✅")
    def register_faculty(self):
        faculty = Faculty_member(member_id_input(),faculty_name_input(),issued_books_input(),"Member")
        self.member_details[faculty.member_id] = faculty
    def search_member(self):
        member_id_for_search = member_id_input()
        if member_id_for_search not in self.member_details:
            print("Member Not Found ❌")
        else:
            member = self.member_details[member_id_for_search]
            member.display_faculty()
            
    def view_all_faculty(self):
        count = 1
        for i in self.member_details:
            member = self.member_details[i]
            member.display_faculty()
            if count ==10:    # how many data you want to show
                break
            count += 1
            
    def remove_faculty(self):
        user_remove_input = book_id_input()
        if user_remove_input not in self.member_details:
            print("Member Not Found For Delete ❌")
            
        else:
            del self.member_details[user_remove_input]
            print(f"Member {user_remove_input} Deleted Succesfully ✅")