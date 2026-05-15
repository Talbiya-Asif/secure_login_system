from database import init_db
from auth import register_user, login_user, username_exists

def get_username_register():
    """Keep asking for username until a valid unique one is entered."""
    while True:
        username = input("Enter username: ").strip()
        if not username:
            print("Error: Username cannot be empty. Try again.")
        elif username_exists(username):
            print(f"Error: Username '{username}' already exists. Try again.")
        else:
            return username

def get_password_register():
    """Keep asking for password until a valid one is entered."""
    while True:
        password = input("Enter password: ").strip()
        if not password:
            print("Error: Password cannot be empty. Try again.")
        elif len(password) < 6:
            print("Error: Password must be at least 6 characters. Try again.")
        else:
            return password

def get_username_login():
    """Keep asking for username until an existing one is entered."""
    while True:
        username = input("Enter username: ").strip()
        if not username:
            print("Error: Username cannot be empty. Try again.")
        elif not username_exists(username):
            print(f"Error: Username '{username}' not found. Try again.")
        else:
            return username

def main():
    """Main function to run the Secure Login System."""
    init_db()
    
    while True:
        print("\n=== Secure Login System ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("\nEnter choice: ")

        if choice == "1":
            username = get_username_register()
            password = get_password_register()
            register_user(username, password)

        elif choice == "2":
            username = get_username_login()
            
            for attempt in range(3):
                password = input("Enter password: ").strip()
                result = login_user(username, password)
                if result == "success":
                    break
                elif result == "locked":
                    break

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()