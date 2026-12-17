from utility import file_as_list

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day12_test.txt'
else:
    file_name = 'input\\day12.txt'


# Part 1 count
count1 = 1

class Room:
    def __init__(self, name, recursive, mundane):
        self.name = name
        self.recursive = recursive
        self.mundane = mundane


def get_empty_cell(grid, side):
    y_start = 0
    y_end = len(grid)
    x_start = 0
    x_end = len(grid[0])
    if side == "U":
        y_end = y_start + 1
    elif side == "D":
        y_start = y_end - 1
    elif side == "L":
        x_end = x_start + 1
    elif side == "R":
        x_start = x_end - 1
    for y in range(y_start, y_end):
        for x in range(x_start, x_end):
            if grid[y][x] == ".":
                return (y, x)

def get_neighbor(cell, direction):
    if direction == "U":
        return (cell[0] - 1, cell[1])
    if direction == "D":
        return (cell[0] + 1, cell[1])
    if direction == "L":
        return (cell[0], cell[1] - 1)
    if direction == "R":
        return (cell[0], cell[1] + 1)

def can_move(grid, neighbor):
    y = neighbor[0]
    x = neighbor[1]
    if y < 0 or y >= len(grid):
        return False
    if x < 0 or x >= len(grid[0]):
        return False
    if grid[y][x] == "#":
        return False
    return True

# number of steps from one side of a mundane grid to another, -1 if none
def get_mundane_distance(grid, side, other_side):
    start = get_empty_cell(grid, side)
    goal = get_empty_cell(grid, other_side)

    dist = 0
    cells_visited = [start]
    cells_to_expand = [start]
    look_for_more = True
    while look_for_more:
        look_for_more = False
        dist += 1
        cells_being_expanded = cells_to_expand.copy()
        cells_to_expand = []
        for cell in cells_being_expanded:
            for direction in "UDLR":
                neighbor = get_neighbor(cell, direction)
                if neighbor == goal:
                    return dist
                if neighbor in cells_visited:
                    continue
                if can_move(grid, neighbor):
                    look_for_more = True
                    cells_visited.append(neighbor)
                    cells_to_expand.append(neighbor)
    return -1

def is_on_side(grid, x, y, side):
    if side == "U" and y == 0:
        return True
    if side == "D" and y == len(grid) - 1:
        return True
    if side == "L" and x == 0:
        return True
    if side == "R" and x == len(grid[0]) - 1:
        return True
    return False

def get_entry_side(direction):
    if direction == "U":
        return "D"
    if direction == "D":
        return "U"
    if direction == "L":
        return "R"
    if direction == "R":
        return "L"

# number of steps from one side of a recursive grid to another, -1 if none
def get_recursive_distance(level, grid, side, other_side):
    current_distances = {}
    cells_to_expand = []
    for y in range(0, len(grid)):
        for x in range(0, len(grid[0])):
            xy = (y, x)
            for direction in "ULDR":
                current_distances[(x, y, direction)] = -1
            if is_on_side(grid, x, y, side):
                current_distances[(x, y, side)] = 0
                cells_to_expand.append(xy)

    look_for_more = True
    while look_for_more:
        look_for_more = False
        cells_being_expanded = cells_to_expand.copy()
        cells_to_expand = []
        for cell in cells_being_expanded:
            for entry_side in "ULDR":
                if current_distances[(cell[1], cell[0], entry_side)] == -1:
                    continue
                for direction in "ULDR":
                    if direction == entry_side:
                        continue
                    neighbor = get_neighbor(cell, direction)
                    if neighbor[0] < 0 or neighbor[0] >= len(grid):
                        continue
                    if neighbor[1] < 0 or neighbor[1] >= len(grid[0]):
                        continue
                    recursive_id = grid[cell[0]][cell[1]]
                    distance = distances[level - 1][recursive_id + entry_side + direction]
                    if distance == -1:
                        continue
                    distance = current_distances[(cell[1], cell[0], entry_side)] + 1 + distance # 1 = cost of entering new section
                    k = (neighbor[1], neighbor[0], get_entry_side(direction))
                    if current_distances[k] == -1 or current_distances[k] > distance:
                        look_for_more = True
                        current_distances[k] = distance
                        cells_to_expand.append(neighbor)

    best_distance = -1
    for y in range(0, len(grid)):
        for x in range(0, len(grid[0])):
            if is_on_side(grid, x, y, other_side):
                for entry_side in "ULDR":
                    if entry_side == other_side:
                        continue
                    if current_distances[(x, y, entry_side)] == -1:
                        continue
                    recursive_id = grid[y][x]
                    distance_final_step = distances[level - 1][recursive_id + entry_side + other_side]
                    if distance_final_step == -1:
                        continue
                    distance = current_distances[(x, y, entry_side)] + distance_final_step
                    if best_distance == -1 or (distance != -1 and best_distance > distance):
                        best_distance = distance
    return best_distance

list_of_strings = file_as_list(file_name)

levels = 8

current = []
rms = []
rooms = {}

i = 0

for l in list_of_strings:
    if len(l) > 0:
        current.append(l)
    elif i < 3:
        current.append(l)
        i += 1
    elif len(current) > 0:
        rms.append(current)
        current = []
        i = 0

rms.append(current)

for r in rms:
    room_name = r[0][-3]
    is_recursive = True
    recursive = []
    mundane = []
    for index, line in enumerate(r):
        if index in [0, 1]:
            continue
        if is_recursive == True and len(line) > 0:
            recursive.append(list(line))
        elif is_recursive:
            is_recursive = False
        elif len(line) > 0:
            mundane.append(list(line))
    rooms[room_name] = Room(room_name, recursive, mundane)

distances = [{}]

for room in rooms.values():
    for side in "UDLR":
        for other_side in "UDLR":
            if other_side > side:
                distance = get_mundane_distance(room.mundane, side, other_side)
                distances[0][room.name + side + other_side] = distance
                distances[0][room.name + other_side + side] = distance


for level in range(1, levels + 2):
    distances.append({})
    for room in rooms.values():
        for side in "UDLR":
            for other_side in "UDLR":
                if other_side > side:
                    distance = get_recursive_distance(level, room.recursive, side, other_side)
                    distances[level][room.name + side + other_side] = distance
                    distances[level][room.name + other_side + side] = distance

count1 = distances[levels + 1]["TLR"]

print('Part 1 answer: ' + str(count1))