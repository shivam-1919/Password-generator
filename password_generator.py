import random

print("Welcome to password generator")

letters = ['a','b','c','d','e','f','g','h','i','j','k','l',''
'          m','n','o','p','q','r','s','t','u','v','w','x','y','z',
          'A','B','C','D','F','E','G','H','I','J','K','L','M',
          'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
          ]

numbers = ['1','2','3','4','5','6','7','8','9','0']

symbols = ['!','@',"#",'$','%','^','&','*','(',')','-','+']

n_letter =  int(input("Enter number of letters:"))
n_number = int(input("Enter number of numbers:"))
n_symbols = int(input("Enter number of symbol:"))

password_l = []

for i in range(1,n_letter+1):
    password_l +=  random.choice(letters)
    
for i in range(1,n_number+1):
    password_l += random.choice(numbers)
    

for i in range(1,n_symbols+1):
    password_l += random.choice(symbols)
    
random.shuffle(password_l)

password = ""

for i in password_l:
    password += i

print(password)   
