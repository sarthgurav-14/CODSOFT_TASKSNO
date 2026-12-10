
import random
import string

print("===== PASSWORD GENERATOR =====")

# Ask the user for password length
length = int(input("Enter the desired password length: "))

# Check password length
if length <= 0:
    print("Please enter a valid password length.")

else:
    # Combine letters, numbers, and special characters
    characters = string.ascii_letters + string.digits + string.punctuation

    # Generate random password
    password = ''.join(random.choice(characters) for i in range(length))

    # Display generated password
    print("\nYour Generated Password is:", password)
