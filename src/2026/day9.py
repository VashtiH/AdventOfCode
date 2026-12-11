from utility import file_as_grid, do_grid_stuff
import copy

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day9_test.txt'
else:
    file_name = 'input\\day9.txt'


# Part 1 count
count1 = 0
# Part 2 count
count2 = 0


def get_connection_up(x, y):
    if y == 0:
        return "N"
    if grid[y - 1][x] in "#-LJ":
        return "N"
    if grid[y - 1][x] in "|F7":
        return "Y"
    return "?"

def get_connection_down(x, y):
    if y == len(grid) - 1:
        return "N"
    if grid[y + 1][x] in "#-F7":
        return "N"
    if grid[y + 1][x] in "|LJ":
        return "Y"
    return "?"

def get_connection_left(x, y):
    if x == 0:
        return "N"
    if grid[y][x - 1] in "#|7J":
        return "N"
    if grid[y][x - 1] in "-FL":
        return "Y"
    return "?"

def get_connection_right(x, y):
    if x == len(grid[0]) - 1:
        return "N"
    if grid[y][x + 1] in "#|FL":
        return "N"
    if grid[y][x + 1] in "-7J":
        return "Y"
    return "?"

def set_values(grid, x, y, up, down, left, right):
    if up + down == "YY" or left + right == "NN":
        grid[y][x] = "|"
    if left + right == "YY" or up + down == "NN":
        grid[y][x] = "-"
    if right + down == "YY" or up + left == "NN":
        grid[y][x] = "F"
    if left + down == "YY" or up + right == "NN":
        grid[y][x] = "7"
    if right + up == "YY" or down + left == "NN":
        grid[y][x] = "L"
    if left + up == "YY" or down + right == "NN":
        grid[y][x] = "J"

def set_grid_values(grid, x, y, check_all):
    if grid[y][x]!= ".":
        return

    up = get_connection_up(x, y)
    down = get_connection_down(x, y)
    left = get_connection_left(x, y)
    right = get_connection_right(x, y)

    if check_all == 1:
        if up == "Y":
            if would_form_incomplete_loop(x, y, -1, 0, 0, -1):
                left = "N"
            if would_form_incomplete_loop(x, y, -1, 0, 0, 1):
                right = "N"
            if would_form_incomplete_loop(x, y, -1, 0, 1, 0):
                down = "N"
        if down == "Y":
            if would_form_incomplete_loop(x, y, 1, 0, 0, -1):
                left = "N"
            if would_form_incomplete_loop(x, y, 1, 0, 0, 1):
                right = "N"
            if would_form_incomplete_loop(x, y, 1, 0, -1, 0):
                up = "N"
        if left == "Y":
            if would_form_incomplete_loop(x, y, 0, -1, -1, 0):
                up = "N"
            if would_form_incomplete_loop(x, y, 0, -1, 1, 0):
                down = "N"
            if would_form_incomplete_loop(x, y, 0, -1, 0, 1):
                right = "N"
        if right == "Y":
            if would_form_incomplete_loop(x, y, 0, 1, -1, 0):
                up = "N"
            if would_form_incomplete_loop(x, y, 0, 1, 1, 0):
                down = "N"
            if would_form_incomplete_loop(x, y, 0, 1, 0, -1):
                left = "N"

    set_values(grid, x, y, up, down, left, right)

def set_known_grid_values(grid, x, y):
    set_grid_values(grid, x, y, 0)

def set_unknown_grid_values(grid, x, y):
    set_grid_values(grid, x, y, 1)

def would_form_incomplete_loop(x, y, y1, x1, y2, x2):
    current_r = y + y1
    current_c = x + x1
    number_cells = 2 # (r, c) and (r + dr, c + dc)
    while True:
        if current_r == y + y2 and current_c == x + x2:
            break
        cell = grid[current_r][current_c]
        if cell == ".":
            break
        number_cells += 1
        if cell in "|LJ" and y1 != 1:
            y1 = -1
            x1 = 0
            current_r = current_r + y1
            current_c = current_c + x1
            continue
        if cell in "|F7" and y1 != -1:
            y1 = 1
            x1 = 0
            current_r = current_r + y1
            current_c = current_c + x1
            continue
        if cell in "-7J" and x1 != 1:
            y1 = 0
            x1 = -1
            current_r = current_r + y1
            current_c = current_c + x1
            continue
        if cell in "-FL" and x1 != -1:
            y1 = 0
            x1 = 1
            current_r = current_r + y1
            current_c = current_c + x1
            continue
    if current_r == y + y2 and current_c == x + x2 and number_cells < number_traces:
        return True
    return False

def calculate_all_tiles():
    count = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            count += calculate_tile(grid, x, y)
    return count


def calculate_tile(grid, x, y):
    base_time = 0
    if grid[y][x] == '|':
        base_time = 2
    if grid[y][x] == '-':
        base_time = 3
    if grid[y][x] == 'F':
        base_time = 5
    if grid[y][x] == '7':
        base_time = 7
    if grid[y][x] == 'L':
        base_time = 11
    if grid[y][x] == 'J':
        base_time = 13
    return base_time * ((y + 1) + (x * 1000))

grid = file_as_grid(file_name)

prev_grid = []

while grid != prev_grid:
    prev_grid = copy.deepcopy(grid)
    do_grid_stuff(grid, set_known_grid_values)

count1 = calculate_all_tiles()

prev_grid = []
number_traces = sum(item != '#' for row in grid for item in row)

while grid != prev_grid:
    prev_grid = copy.deepcopy(grid)
    do_grid_stuff(grid, set_unknown_grid_values)

count2 = calculate_all_tiles()

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))