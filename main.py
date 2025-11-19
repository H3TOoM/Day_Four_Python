## For Loop = executes a block of code a specified number of times
# or iterates over a sequence (like a list, tuple, or string).

## Example 1: Counting from 1 to 10
# for i in range(1, 11):
#     print(i)

## To Reverse Count from 10 to 1
# for i in range(10, 0, -1):
#     print(i)

## To Reverse Count from 10 to 1 By Reversed Function
# for i in reversed(range(1, 11)):
#     print(i)

## We Can Add A step value to the range function
# for i in range(1, 21, 2):  # This will print odd numbers from 1 to 20
#     print(i)

## To Print Even Numbers from 2 to 20
# for i in range(2, 21, 2):
#     print(i)

# credit_number = "1234-5678-9012-3456"
# for x in credit_number:
#     print(x)

## continue Statement = skips the current iteration
# and moves to the next iteration of the loop
## break Statement = exits the loop entirely

# for i in range(1, 11):
#     if i == 5:
#         continue  # Skip the number 5
#     print(i)

# print("-----")

# for i in range(1, 11):
#     if i == 5:
#         break  # Exit the loop when i is 5
#     print(i)


## Exrecise: Countdown timer program
import time # Import the time module to use sleep function

# countdown timer function
# def countdown_timer(seconds):
#     for i in range(seconds, 0, -1):
#         secs = i % 60 # To calculate seconds, we use modulo 60
#         minutes = int(i / 60) % 60 # To calculate minutes, we divide by 60
#         hours = int(i / 3600) % 24 # To calculate hours, we divide by 3600 (60*60)
#         print(f"Time Remaining: {hours:02}:{minutes:02}:{secs:02}") # Format the time as HH:MM:SS
#         time.sleep(1)  # Pause for 1 second
#     print("Time's up!") # Notify when the countdown is complete


# seconds = int(input("Enter the number of seconds for the countdown: ")) 
# countdown_timer(seconds)  # Start a countdown from the specified number of seconds


## Nested For Loop = a for loop inside another for loop
# for i in range(1, 4):  # Outer loop
#     for j in range(1, 4):  # Inner loop
#         print(f"i = {i}, j = {j}")

## Triangle Pattern
# rows = 5 # Number of rows for the triangle
# for i in range(1, rows + 1): # Outer loop for each row
#     for j in range(1, i + 1): # Inner loop for printing stars in each row
#         print("*", end=" ")  # Print star and stay on the same line
#     print()  # Move to the next line after each row


## Today I Learned (TIL)
# For loops can be nested to create complex patterns and structures.
# The range function can take a step value to control the increment/decrement.
# The time module can be used to create delays in execution, useful for countdowns.

## Some Notes:
# 1. The range function is versatile and can be used for counting, iterating, and controlling loop behavior.
# 2. The continue and break statements provide control over loop execution.
# 3. Nested loops are powerful for generating patterns and handling multi-dimensional data.

## Happy Coding! :)
## End of main.py
## Alaways remember: "Continuous practice is the key to mastery!"
## Stay curious and keep learning new things every day.
## See you in the next lesson!
## Goodbye! 👋

