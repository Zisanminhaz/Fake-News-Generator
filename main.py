import random

# Predefined lists of possible actions and places
actions = ["launches", "cancels", "dances with", "eats", "declares war on"]
places = ["at the National Parliament", "in a Dhaka rickshaw", "at the Sundarbans", "inside a Bangladeshi tea stall", "at Cox's Bazar beach"]

# Start the loop that continues until the user says no
while True:
    # Ask the user to input 
    subject = input("Enter the subject (e.g., 'Sheikh Hasina', 'A Dhaka Rickshaw Driver'): ").strip()
    
    # If the subject is empty
    if not subject:
        print("Please enter a valid subject.")
        continue

    # Randomly choose one action and one place
    action = random.choice(actions)
    place = random.choice(places)

    # Combine the user input with random action and place to create the headline
    headline = f"BREAKING: {subject} {action} {place}!"
    
    # Print the fake news headline
    print(headline)
    
    # Ask the user if they want to generate another headline
    user_input = input("Do you want to generate another headline? (yes/no): ").strip().lower()
    
    # If the user says no, end the loop
    if user_input == 'no':
        print("Goodbye!")
        break
