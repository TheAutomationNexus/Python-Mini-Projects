#Importing modules
import secrets
import string
#Printing Banner
print("="*38)
print("Password Generator & Strength Checker")
print("="*38)
#Defining functions
#1.Function for generating password
def passwords(length,use_upper,use_lowercase,digits,symbols):
    char_pool=""
    if use_upper:
        char_pool+=string.ascii_uppercase
    if use_lowercase:
        char_pool+=string.ascii_lowercase
    if digits:
        char_pool+=string.digits
    if symbols:
        char_pool+=string.punctuation
    if not char_pool:
        return None
    password=""
    for _ in range(length):
        password+=secrets.choice(char_pool)
    return password

#2.Function for checking password strength
def check_strength(us_pw):
    score=0
    feedback=[]
    if len(us_pw)>=8:
        score+=1
    else:
        feedback.append("Standard password should contain 8 characters.")
    if any(char.isupper() for char in us_pw):
        score+=1
    else:
        feedback.append("Enter at least single uppercase letter.")
    if any(char.islower() for char in us_pw):
        score+=1
    else:
        feedback.append("Enter at least single lowercase letter.")
    if any(char.isdigit() for char in us_pw):
        score+=1
    else:
        feedback.append("Enter at least single number or digit")
    if any(char in string.punctuation for char in us_pw):
        score+=1
    else:
        feedback.append("Enter at least special character")
    if score<=2:
        rating="Weak"
    elif score<=4:
        rating="Medium"
    else:
        rating="Strong"
    return rating,score,feedback
#Loop for running program
while True:
    try:
        #Getting input
        print("\n1.Generate Password\n2.Strength Checker \n3.Exit")
        user=int(input("Enter choice between 1 to 3:\n"))
        
        if user==3:
            print("Goodbye")
            break
        
        elif user==1:
            #Code for generating password
            try:
                length=int(input("Enter length of password:\n"))
                if length<=0:
                    print("Enter valid number")
                    continue
                else:
                    use_upper=input("Press Enter for uppercase letters or type 'No' to not include:\n").lower().strip()  !="no"
                    use_lowercase=input("Press Enter for lowercase letters or type 'No' to not include:\n").lower().strip()  !="no"
                    digits=input("Press Enter for digits or type 'No' not to include:\n").lower().strip()      !="no"
                    symbols=input("Press Enter for symbols or type 'No' not to include:\n").lower().strip()  !="no"
                    gen=(passwords(length,use_upper,use_lowercase,digits,symbols))
                    if gen is None:
                        print("Error. Select at least single character.")
                    else:
                        print(f"Password Generated: {gen}")
                
            except ValueError:
                print("Try Again.")
                
        elif user==2:
            #Code for checking strength of password
            us_pw=input("Enter Password:\n")
            rating,score,tip=check_strength(us_pw)
            print(f"Password Strength: {rating} \t ({score}/5)")
            for item in tip:
                print(f"-{item}")
                
        else:
            print("Enter only between 1 to 3")
            
    except ValueError:
        print("Try Again.")
    
