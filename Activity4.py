import random

# Pick a random number between 0 and 10
random_number = random.randint(0, 10)

# Get user input
user_number = int(input("Guess a number between 0 and 10: "))

# Compare numbers and print result
if user_number == random_number:
    print("Nmbers Match")
elif user_number > random_number:
    print("Chosen number is too high")
else:
    print("Choose number is too low")        