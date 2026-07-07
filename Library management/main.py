from menu import *
from utility import *
from classes import *
user = Library()
while True:
    print(main_menu)
    user_input = main_user_input()
    if user_input == 1:
        while True:
            print(book_menu)
            user_book_input = book_user_input()
            
            if user_book_input == 1:
                user.add_book()
                
            elif user_book_input ==2:
                user.search_book()
                break
                
            elif user_book_input ==3:
                user.view_all_books()
                break
            elif user_book_input ==4:
                user.update_book()
                break
            elif user_book_input ==5:
                user.delete_book()
                break
            elif user_book_input ==6:
                break
    
    elif user_input ==2:
        print(member_menu)
        member_input = book_user_input()
        
        if member_input ==1:
            user.register_student()
            
        elif member_input ==2:
            user.register_faculty()
            
        elif member_input ==3:
            user.search_member()
            
        elif member_input ==4:
            user.view_all_faculty()
            
        elif member_input ==5:
            user.remove_faculty()   
            
        elif member_input ==6:
            break   
        
    elif user_input ==3:
        print("This Feature Is Coming In Future Update ")
        
    elif user_input ==4:
        print("This Feature Is Coming In Future Update ")
        
    elif user_input ==5:
        break          
print("Thanks For Using SALMAN NAFEES KHAN`s System ❤")