roles = {
    "Admin": ["Read", "Write", "Delete"],
    "Teacher": ["Read", "Write"],
    "Student": ["Read"]
}

user_role = input("Enter role (Admin/Teacher/Student): ")
requested_permission = input("Enter permission (Read/Write/Delete): ")

if user_role in roles:
    if requested_permission in roles[user_role]:
        print("Access Granted")
    else:
        print("Access Denied")
else:
    print("Invalid Role")
