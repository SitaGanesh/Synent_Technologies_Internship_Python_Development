
import random
import string

print("===== PASSWORD GENERATOR =====")

# Get password length from user
length = int(input("Enter password length: "))

if length < 4:
    print("Password length must be at least 4.")

else:
    # Define character categories
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    numbers = string.digits
    special_characters = string.punctuation

    # Ensure at least one character from each category
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(numbers),
        random.choice(special_characters)
    ]

    # Combine all character categories
    all_characters = uppercase + lowercase + numbers + special_characters

    # Generate remaining characters
    for i in range(length - 4):
        password.append(random.choice(all_characters))

    # Shuffle the password characters
    random.shuffle(password)

    # Convert list into a string
    final_password = "".join(password)

    print("\nYour generated password is:", final_password)
