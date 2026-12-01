import math

from utility import file_as_list, file_as_grid_with_whitespace

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day6_test.txt'
else:
    file_name = 'input\\day6.txt'

def do_operations(num_lists, operators):
    count = 0
    for index, num_list in enumerate(num_lists):
        operator = operators[index]
        total = 0
        if operator == '+':
            total = sum(num_list)
        if operator == '*':
            total = math.prod(num_list)
        count += total
    return count

# Read the file into the list of strings
list_of_strings = file_as_list(file_name)
grid_of_strings = file_as_grid_with_whitespace(file_name)[:-1]
grid_of_strings_transposed = [''.join(list(row)).strip() for row in zip(*grid_of_strings)]

# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

part1_list_of_nums = []
part2_list_of_nums = [[]]
list_of_operators = [operator for operator in list_of_strings[-1].split(' ') if operator != '']

for line in list_of_strings[:-1]:
    p1_num_list = [int(num) for num in line.split(' ') if num != '']
    if len(p1_num_list) > len(part1_list_of_nums):
        for i in range(len(part1_list_of_nums), len(p1_num_list)):
            part1_list_of_nums.append([])
    for i, p1 in enumerate(p1_num_list):
        part1_list_of_nums[i].append(p1)

for index, line in enumerate(grid_of_strings_transposed):
    if line == '' and index != len(grid_of_strings_transposed) - 1:
        part2_list_of_nums.append([])
    elif line != '':
        part2_list_of_nums[-1].append(int(line))

count1 = do_operations(part1_list_of_nums, list_of_operators)
count2 = do_operations(part2_list_of_nums, list_of_operators)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))