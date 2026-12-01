# Set this to toggle between test input and puzzle input
from utility import file_as_grid, print_grid, do_grid_stuff

test = False

if test:
    file_name = 'input\\day7_test.txt'
else:
    file_name = 'input\\day7.txt'


def make_move_part1(grid, pos_x, pos_y):
    if (grid[pos_y][pos_x] == 'S' or grid[pos_y][pos_x] == '|') and (pos_y + 1) < len(grid) and grid[pos_y + 1][
        pos_x] == '.':
        grid[pos_y + 1][pos_x] = '|'
    elif (grid[pos_y][pos_x] == 'S' or grid[pos_y][pos_x] == '|') and (pos_y + 1) < len(grid) and grid[pos_y + 1][ pos_x] == '^':
        if pos_x - 1 > -1:
            grid[pos_y + 1][pos_x - 1] = '|'
        if pos_x + 1 < len(grid[pos_y + 1]):
            grid[pos_y + 1][pos_x + 1] = '|'

def split_count(grid, pos_x, pos_y, count):
    if pos_y - 1 < 0 or pos_y >= len(grid) or pos_x >= len(grid[pos_y]) or grid[pos_y][pos_x] != '^':
        return count
    if grid[pos_y - 1][pos_x] == '|':
        return count + 1
    return count

def make_move_part2(grid, pos_x, pos_y):
    if grid[pos_y][pos_x] == 'S':
        grid[pos_y][pos_x] = '1'
    if grid[pos_y][pos_x] == '.':
        grid[pos_y][pos_x] = '0'
    if grid[pos_y][pos_x] == '^':
        grid[pos_y][pos_x] = '0'

    if pos_y + 1 < len(grid) :
        if grid[pos_y + 1][pos_x] == '.':
            grid[pos_y + 1][pos_x] = grid[pos_y][pos_x]
        elif grid[pos_y + 1][pos_x] != '^':
            grid[pos_y + 1][pos_x] = str(int(grid[pos_y][pos_x]) + int(grid[pos_y + 1][pos_x]))
        else:
            if pos_x - 1 >= 0 and grid[pos_y + 1][pos_x - 1] != '.':
                grid[pos_y + 1][pos_x - 1] = str(int(grid[pos_y][pos_x]) + int(grid[pos_y + 1][pos_x - 1]))
            elif pos_x - 1 >= 0:
                grid[pos_y + 1][pos_x - 1] = grid[pos_y][pos_x]
            if pos_x + 1 < len(grid[pos_y + 1]) and grid[pos_y + 1][pos_x + 1] != '.':
                grid[pos_y + 1][pos_x + 1] = str(int(grid[pos_y][pos_x]) + int(grid[pos_y + 1][pos_x + 1]))
            elif pos_x + 1 < len(grid[pos_y + 1]):
                grid[pos_y + 1][pos_x + 1] = grid[pos_y][pos_x]
    elif pos_x - 1 >= 0:
            grid[pos_y][pos_x] = str(int(grid[pos_y][pos_x]) + int(grid[pos_y][pos_x - 1]))

grid_of_strings = file_as_grid(file_name)

# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

do_grid_stuff(grid_of_strings, make_move_part1)

for y in range(len(grid_of_strings)):
    for x in range(len(grid_of_strings[y])):
        count1 = split_count(grid_of_strings, y, x, count1)

grid_of_strings = file_as_grid(file_name)
do_grid_stuff(grid_of_strings, make_move_part2)

count2 = int(grid_of_strings[len(grid_of_strings) - 1][len(grid_of_strings[len(grid_of_strings) - 1]) - 1])

#print_grid(grid_of_strings)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))
