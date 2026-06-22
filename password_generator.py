import string
import random

while True:
    
    try:
        pass_length = int(input("enter the length of password: "))       #asks user to enter password length

        if pass_length <= 0:
            print("enter a positive number! ")         #control statement for if password length is less than 0
            continue

        letter = input("do you want letters in your password? (yes/no) : ").lower()  #asks user to add letters in password

        digit = input("do you want digits in your password? (yes/no) : ").lower()   #asks user to add digits in password

        special_symbols = input("do you want special symbols(@, #, $, %, ^, &, *, (, ) in your password? (yes/no) : ").lower    #asks user to add special symbols in password

        characters = ""       #identifier for characters

        if letter == "yes" :         
            characters += string.ascii_letters

        if digit == "yes" :
            characters += string.digits

        if special_symbols == "yes" :
            characters += string.punctuation

        if letter == "no" and digit == "no" and special_symbols == "no":     
            print("you have to choose one format to create password! ")
            continue

        if characters == "":
            print("Select at least one character type!")
            continue


        password = ""
        for i in range(pass_length):
            password += random.choice(characters)       #for random characters in password
        
        print("password : ", password)

    except ValueError:                #exception handling
        print("enter a positive number for password length! ")