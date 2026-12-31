correct_password = "Cyber123"
correct_otp = "4567"

password = input("Enter password: ")
otp = input("Enter OTP: ")

if password == correct_password and otp == correct_otp:
    print("Authentication Successful")
else:
    print("Authentication Failed")
