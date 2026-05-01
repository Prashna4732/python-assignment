#Q.1

Name ='rahUl DahaL'
print(Name.title())

#Q.2

password = 'Pass@123'
print(password)
print(password.lower())

#Q.3

movie_name = 'spider-man no way home'
print(movie_name.title())

#Q.4

headline = 'annual sports day'
print(headline.upper())

#Q.5

sentence = 'hELLO wORLD'
print(sentence.swapcase())

#Q.6

error = 'System error detected, error code 404'
print(error.find("error"))

#Q.7

email = input("Enter your E-mail adress : ")
if email.endswith ("@gmail.com"):
    print("It's valid")
else:
    print("It's invalid")

 #Q.8

message = 'Get free stuff, free gifts and free coupons now!'
print(message.count("free")) 

#Q.9

URL = input("Enter website URL : ")
if URL.startswith('https'):
    print("valid")
else:
    print("Invalid*")

#Q.10

Resume = input("Resume details: ")
if 'python' in Resume :
    print(" 'python' found ")
else:
    print(" 'python' not found ")

#Q.11

Message = 'Transaction FAILED due to low balance'
print(Message.index("FAILED"))

#Q.12

File_Name = 'budget_report.pdf'
if File_Name.endswith(".pdf"):
    print("The file is a PDF document.")
else:
    print("The file is not a PDF document.")

#Q.13

Phone_Number = '+9779841123111'
print(Phone_Number.startswith('+977'))

#Q.14

url = 'https://www.moha.gov.np/'
print(url.endswith(".gov.np/"))

#Q.15

feedback = '    Great service!  '
print(feedback.strip())

#Q.16

message = 'I hate this, hate it completely'
print(message.replace("hate","****"))

#Q.17

filename = '///student_records.pdf'
print(filename.lstrip('/'))

#Q.18

price = "Price: $120.33 "
new_price = price.rstrip().replace("price:", "").replace("$", "").strip()
print(new_price)

#Q.19

phone_num = "+977 984-123-4567"
print(phone_num.replace("-", ""))

#Q.20

student_data = "Aarav,22,Kathmandu,Computer Science"
for field in student_data.split(","):
    print(field)

#Q.21

stored_tags = "Python, Coding, Nepal, Tech"
print("#" + " #".join(stored_tags.split(", ")))

#Q.22

passengers = "Ram, Shyam, Hari, Sita"
names = passengers.split(", ")
count = 0
for person in names:
    count += 1

print("Passengers =", count)

#Q.23

words = ['The', 'flight', 'departs', 'at', '6AM']
print(" ".join(words))

#Q.24

age1 = input("Enter first age: ")
age2 = input("Enter second age: ")
print(age1, "=>", "Valid" if age1.isdigit() else "Invalid")
print(age2, "=>", "Valid" if age2.isdigit() else "Invalid")

#Q.25

username = input("Enter username: ")
if username.isalnum():
    print("Valid username")
else:
    print("Invalid username")

#Q.26

name = input("Enter name: ")
if name.isalpha():
    print("Valid name")
else:
    print("Invalid name")

#Q.27

pin = input("Enter PIN: ")
if pin.isupper():
    print("Valid PIN")
else:
    print("Invalid PIN")

#Q.28

field = input("Enter value: ")
if field.strip() == "":
    print("Empty field")
else:
    print("Field has data")

