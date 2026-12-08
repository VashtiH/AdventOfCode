from utility import file_as_line_without_newlines
from collections import deque

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day5_test.txt'
else:
    file_name = 'input\\day5.txt'

# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

# Does the append command
def append(value, command):
    # Return the integer value of the current + the command added to the right side
    return int(str(value) + command)

# Does the multiply command
def multiply(value, command):
    # Return the current value times the command
    return value * int(command.replace('*', ''))

# Does the divide command
def divide(value, command):
    # Returns the current value divided by the command using integer division
    return value // int(command.replace('/', ''))

# Does the replace command
def replace(value, command):
    # Get the value that should be replaced
    to_replace = command.split('-')[0]
    # Get the value that should replace the to_replace
    replace_with = command.split('>')[1]
    # Return the integer value of a string where digits have been replaced
    return int(str(value).replace(to_replace, replace_with))

# Does the octal command
def octal(value):
    # Converts the value to an octal string without the prefix, then returns this string as an int
    return int(format(value, 'o'))

# Does the backspace command
def backspace(value):
    # Returns the value after integer division by 10 (which removes the rightmost digit)
    return value // 10

# Does the appropriate command according to the contents
def do_command(command_value, command):
    # A command containing '*' should be multiplied
    if '*' in command:
        num = multiply(command_value, command)
    # A command containing '/' should be divided
    elif '/' in command:
        num = divide(command_value, command)
    # A command containing '->' (or '>') should have digits replaced as directed
    elif '>' in command:
        num = replace(command_value, command)
    # An 'oct' command should be converted to octal and then stored as an int
    elif command == "oct":
        num = octal(command_value)
    # A 'bksp' command should remove the rightmost digit
    elif command == "bksp":
        num = backspace(command_value)
    # If the number is only a digit (none of the above), should be appended to the right of the value
    else:
        num = append(command_value, command)

    # Returns the calculated new value
    return num

# Read the file into a single line without whitespaces
file_as_line = file_as_line_without_newlines(file_name)

# Get the list of available buttons with brackets removed
button_list = file_as_line.replace('[', '').replace(']', '').split(' ')

# Only distinct values are needed.  These should be stored as a set
values = set()

# Get every combination of 3 buttons...
for button1 in button_list:
    for button2 in button_list:
        for button3 in button_list:
            # And add the results to the values set (gets only distinct values)
            values.add(do_command(do_command(do_command(0, button1), button2), button3))

# Store the sum of the values
count1 = sum(values)

# Re-initialize values
values = set()
# Initialize the search list
search = deque([0])

# Do a breadth-first search
while search:
    # Gets the most recent value added to the queue
    start_value = search.popleft()
    # For each button in the list...
    for button in button_list:
        # Find the next value reached using this button
        new_value = do_command(start_value, button)
        # If the new value is greater than 4 digits in length or in the values list, skip it
        if new_value > 9999 or new_value in values:
            continue
        # Add the found value to the values set
        values.add(new_value)
        # Append the new value to be searched
        search.append(new_value)

# Store the sum of the values
count2 = sum(values)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))