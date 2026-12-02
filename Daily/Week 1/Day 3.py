#Function(parameter, return)
#validate_email(email)

def validate_email(email):
    return "@" in email and email.endswith(".com")

print(validate_email("testing1122@gmail.com")) #True
print(validate_email("testmail.com")) #False

#Function menerima email (parameter), lalu return True/False.