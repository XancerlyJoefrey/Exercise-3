try:
    print("Please Input: ")
    username = input("Username: ")
    age = int(input("Age: "))   # convert to integer

    if age <= 0:
        raise ValueError("Are you a newborn baby? Your age must be more than zero or a positive number.")

    with open("users.txt", "a") as file:
        file.write(f"{username} - {age}\n")

    print("\nUser's data is successfully saved!\n")

except ValueError as e:
    print("Invalid Input!", e)
except Exception as e:
    print("Error: Something went wrong.", e)
finally:
    print("System Complete.")