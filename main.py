full_name = input("Enter your full name: ")
email = input('Enter your email: ')

while full_name == '':
    print('Please enter your name.')
    full_name = input("Enter your full name: ")

print('OKAY NEXT ONE......')

password = input('Enter your password: ')
while password == full_name or '':
    print(" Password must not be left empty or same as your name.")
    password = input('Enter your password: ')

print("ASJDIJFA")