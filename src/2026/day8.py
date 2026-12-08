from utility import file_as_list
import sys

# Set this to toggle between test input and puzzle input
test = True

if test:
    file_name = 'input\\day8_test.txt'
else:
    file_name = 'input\\day8.txt'


# Part 1 count
count1 = ""
# Part 2 count
count2 = 0

def create_password(password, n):
    if len(password) > password_start + password_length:
        return password
    substring = password[n - 1:n + n - 1]
    return create_password(password + substring[::-1], n + 1)

# Read the file into a list of strings
list_of_strings = file_as_list(file_name)

seed = ""
password_start = 0
password_length = 0

for line in list_of_strings:
    if "Seed" in line:
        seed = line.split()[-1]
    elif "Password start" in line:
        password_start = int(line.split()[-1])
    elif "Password length" in line:
        password_length = int(line.split()[-1])

count1 = create_password(seed, 1)[password_start - 1:password_start + password_length - 1]

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))