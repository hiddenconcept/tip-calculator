#intro
import time

print("Starting", end="", flush=True)  # no newline, flush immediately
time.sleep(1)
print(".", end="", flush=True)
time.sleep(1)
print(".", end="", flush=True)
time.sleep(1)
print(".", flush=True)
print(" ")

input("Press Enter to continue...")


import time

print("\nHello & Welcome To My Dine Out Calculator", end="", flush=True)  # no newline, flush immediately
time.sleep(1)
print("!", flush=True)

import time
print(" ")




# Get the bill and number of people
bill = float(input("Enter The Bill Total: $ "))
people =int(input("Enter the number of people: "))


# Ask the user if they want to tip


answer = input("Would you like to tip? (yes/no): ").strip().lower()

if answer == "yes":

    tip_percent = float(input("What percentage would you like to tip? "))
    total_bill = bill + (bill * tip_percent / 100)
    per_person = total_bill / people
    print(f"Your total bill (with tip) is: ${total_bill:.2f}")
    print(f"Each person should pay: ${per_person:.2f}")


if answer == "no":
    per_person = bill / people
    print(f"No tip added. Each person should pay: ${per_person:.2f}")


print(" ")
print(" ")
print(" ")
print("Thank You For Using My Tip Calculator! Have A fantastic day!")



