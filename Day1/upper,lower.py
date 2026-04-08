#enter character identify upper,lower,special ,digit

#char = input("Enter the character: ")

#if char.isupper():
   # print("Uppercase Letter")

#if char.islower():
   # print("Lowercase Letter")

#if char.isdigit():
   # print("Digit")

##if not char.isalnum():
  #  print("Special Character")
# wap a program any one character from keyboard and check it is in upper case,
#lower case, digit, and special symbol so print message with respect to entered value

ch = ord(input("Enter any one character: "))

if ch>=65 and ch<=91:
        print("It is an uppercase letter")
elif ch>=97 and ch<=122:
        print("It is a lowercase letter")
elif ch>=48 and ch<=57:
        print("It is a digit")
else:
        print("It is a special symbol")
