from models.user import User

admin = User(
    None,
    "System Administrator",
    "admin@taxigo.com",
    "9800000000",
    "Admin@123",
    "Administrator"
)

print(admin.hash_password("Admin@123"))