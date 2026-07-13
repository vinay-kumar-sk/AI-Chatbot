from auth import register_user, login_user

success, message = register_user(
    "vinay",
    "123456"
)

print(message)

print(login_user(
    "vinay",
    "123456"
))