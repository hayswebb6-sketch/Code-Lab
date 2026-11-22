import random as rand
from time import perf_counter
import string
import pyautogui as pag
special_chardigit="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()_+|}{:<>?`~"
characters="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
special_char="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()_+|}{:<>?`~"
chardigit="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
guesses=0
def make_password():
    password_length=int(input("How many characters do you want your password to be?\n\n"))
    password_type=input("Do you want your password to contain special characters? (y/n)\n\n").upper()
    if password_type=="Y":
        password="".join(rand.choices(special_chardigit,k=password_length))
        print(f"Password generated. It is {password}\n")
    else:
        password="".join(rand.choices(characters,k=password_length))
    print(f"Password generated. It is {password}\n")
    user_input=input("Do you want to generate another password? (y/n)\n").upper()
    if user_input=="Y":
        make_password()
    elif user_input=="N":
        print("Bye!")
    else:
        print("Invalid input. Please enter y or n. Run this program again.")
def brute_force():
    global users_password
    users_password=input("What is a password that you want me to brute force?\nJust say the password and press enter: ")
    if check_if_digit()==True and check_if_symbol()==False:
        brute_password_digits()
    elif check_if_digit()==False and check_if_symbol()==True:
        brute_password_with_special()
    elif check_if_digit()==True and check_if_symbol()==True:
        brute_password_special_digits()
    else:
        brute_password_normal()
def check_if_digit():
    if any(char.isdigit() for char in users_password):
         brute_password_digits()
         return True
    else:
        return False
def check_if_symbol():
    if any(char in string.punctuation for char in users_password):
        brute_password_with_special()
        return True
    else:
        return False
def brute_password_with_special():
    global guesses
    global users_password
    password_length=len(users_password)
    start_time=perf_counter()
    while True:
        password="".join(rand.choices(special_char,k=password_length))
        if password==users_password:
            end_time=perf_counter()
            elapsed_time=end_time-start_time
            print(f"Password found. It is {password}\nIt was found in {elapsed_time:.2f} seconds with {guesses} guesses.")
            break
        else:
            continue
def brute_password_normal():
    global guesses
    global users_password
    password_length=len(users_password)
    start_time=perf_counter()
    while True:
        password="".join(rand.choices(characters,k=password_length))
        guesses+=1
        if password==users_password:
            end_time=perf_counter()
            elapsed_time=end_time-start_time
            print(f"Password found. It is {password}\nIt was found in {elapsed_time:.2f} seconds with {guesses} guesses.")
            break
        else:
            continue
def brute_password_digits():
    global guesses
    global users_password
    password_length=len(users_password)
    start_time=perf_counter()
    while True:
        password="".join(rand.choices(chardigit,k=password_length))
        guesses+=1
        if password==users_password:
            end_time=perf_counter()
            elapsed_time=end_time-start_time
            print(f"Password found. It is {password}\nIt was found in {elapsed_time:.2f} seconds with {guesses} guesses.")
            break
def brute_password_special_digits():
    global guesses
    global users_password
    password_length=len(users_password)
    start_time=perf_counter()
    while True:
        password="".join(rand.choices(special_chardigit,k=password_length))
        guesses+=1
        if password==users_password:
            end_time=perf_counter()
            elapsed_time=end_time-start_time
            print(f"Password found. It is {password}\nIt was found in {elapsed_time:.2f} seconds with {guesses} guesses.")
            break    
user_input=input("Do you want to generate a password or brute force a password? (g/b)\n").upper()
if user_input=="G":
    make_password()
elif user_input=="B":
    brute_force()
else:
    print("Invalid input. Please enter g or b. Run this program again.")