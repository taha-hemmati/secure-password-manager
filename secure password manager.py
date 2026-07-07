print("===password manager===")
print("""1 - password cheker
2 - add password
3 - show passwords 
4 - exit """)

def chek_streng(password):
   has_upper = False
   has_lower = False
   has_digit = False
   has_special = False
   has_len = False
   special = "!@#$%^&*()_+"
   point = 0
   if len(password) > 7:
      has_len = True
   for character in password:
      if character.isupper():
         has_upper = True
      elif character.islower():
         has_lower = True
      elif character.isdigit():
         has_digit = True
      elif character in special:
         has_special = True
   if has_upper == True:
      point += 1
   if has_lower == True:
      point += 1
   if has_digit == True:
      point += 1
   if has_special == True:
      point += 1
   if has_len == True:
      point += 1 

   if point < 3:
      dificulity = "weak"
   elif 2 < point < 5:
      dificulity = "strong"
   elif point > 4:
      dificulity = "very strong" 

   return point,dificulity,has_upper,has_lower,has_digit,has_special,has_len     
               


def password_cheker():
    print("===password cheker===")
    password = input("enter your password : ") 
    point,dificulity,has_upper,has_lower,has_digit,has_special,has_len =chek_streng(password)
    upper_mark = "[-]"
    if has_upper == True:
      upper_mark = "[+]" 
    print(upper_mark , "has upper")

    lower_mark = "[-]"
    if has_lower == True:
       lower_mark = "[+]" 
    print(lower_mark , "has lower")

    digit_mark = "[-]"
    if has_digit == True:
       digit_mark = "[+]" 
    print(digit_mark , "has digit")

    special_mark = "[-]"
    if has_special == True:
       special_mark = "[+]" 
    print(special_mark , "has special")

    len_mark = "[-]"
    if has_len == True:
      len_mark = "[+]" 
    print(len_mark , "has more than 7 word")

    print("score : " , point , "/5")
    print("dificulity : ",dificulity)   

def add_password():
   website = input("Enter the website : ")
   username = input("Enter user name : ")
   password = input("Enter your password : ") 
   point,dificulity,has_upper,has_lower,has_digit,has_special,has_len =chek_streng(password)


   file = open("passwords.txt" , "a")
   file.write(f"website : {website}\n")
   file.write(f"username : {username}\n")
   file.write(f"password : {password}\n")
   file.write(f"dificulity : {dificulity}\n")
   file.write(f"score of password : {point}\n\n")
   file.close()
   print("informations aded")

def show_passwords():
   file = open("passwords.txt" , "r")
   text = (file.read())
   print(text)
   file.close()

while True:
   try:
      player_choice = int(input("enter your disierd number : "))
      if player_choice == 1:
         password_cheker() 
      elif player_choice == 2:
         add_password()
      elif player_choice == 3:
         file = open("passwords.txt" , "r")
         text = file.read()
         if not text.strip():
            print("you dont have any saved passwords ")
         else:
            print(text)      
      elif player_choice == 4:
         print("exiting...")
         import time
         time.sleep(1)
         exit()
      else:
         print("!your number is wrong!")     
   except:
      print("!enter a number!")

        
