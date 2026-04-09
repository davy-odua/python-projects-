#EMAIL SLICER PROGRAM
#We use string indexing in this program = (index function returns the first instance of a character)

email = input("Enter your email: ")

index = email.index("@")

username = email[0:index]
domain = email[index + 1:]

print(f"Your username is {username} and the domain is {domain}")



