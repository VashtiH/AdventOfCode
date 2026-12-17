from utility import file_as_grid
from collections import deque

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day10_test.txt'
else:
    file_name = 'input\\day10.txt'


# Part 1 count
count1 = 1
# Part 2 count
count2 = 1

def get_starts(grid):
    starts = []
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == '@':
                starts.append((x, y))
    return tuple(starts)

def get_ends(grid):
    ends = []
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == 'S':
                ends.append((x, y))
    return tuple(ends)

def get_possible_moves(grid, x, y):
    up, down, left, right = None, None, None, None
    if y > 0 and grid[y - 1][x] in ".S@":
        up = (x, y - 1)
    if y < len(grid) - 1 and grid[y + 1][x] in ".S":
        down = (x, y + 1)
    if x > 0 and grid[y][x - 1] in ".S@":
        left = (x - 1, y)
    if x < len(grid[y]) - 1 and grid[y][x + 1] in ".S@":
        right = (x + 1, y)
    return up, down, left, right

def get_next_moves(grid, x, y):
    up, down, left, right = get_possible_moves(grid, x, y)
    next_moves = []
    for direction in [up, down, left, right]:
        if direction is None:
            continue
        next_moves.append(direction)
    return next_moves

def search_shortest_route(start, end_value):
    distance_dict = {start: 0}
    queue = deque([start])
    while queue:
        curr_x, curr_y = queue.popleft()
        for next_move in get_next_moves(grid, curr_x, curr_y):
            if next_move not in distance_dict.keys():
                distance_dict[next_move] = distance_dict[(curr_x, curr_y)] + 1
                queue.append(next_move)
    final_distances = []
    for d in distance_dict.keys():
        x, y = d
        if grid[y][x] == end_value:
            final_distances.append(distance_dict[d])
    return min(final_distances), distance_dict

def get_all_next_moves(grid, positions):
    ups = []
    downs = []
    lefts = []
    rights = []
    for x, y in positions:
        up, down, left, right = get_possible_moves(grid, x, y)

        if up is not None:
            ups.append(up)
        else:
            ups.append((x, y))

        if down is not None:
            downs.append(down)
        else:
            downs.append((x, y))

        if left is not None:
            lefts.append(left)
        else:
            lefts.append((x, y))

        if right is not None:
            rights.append(right)
        else:
            rights.append((x, y))

    return tuple(ups), tuple(downs), tuple(lefts), tuple(rights)

def multi_robot_search(starts, ends, distance_dict):
    locations = set()
    location_list = []
    location_list.append((1000000, starts, 0))
    print_command = 0

    while location_list:
        current_score, current_locations, count = location_list.pop(0)
        if current_locations in locations:
            continue
        locations.add(current_locations)
        if count > print_command:
            print_command = count
            location_list.sort()
            if len(location_list) > 10000:
                location_list = location_list[:10000]
        set_check = set(current_locations) & set(ends)
        if len(set_check) == len(current_locations):
            return count

        directions = ((0,1),(0,-1),(1,0),(-1,0))
        for dx, dy in directions:
            valid = False
            next_locations = []
            for x, y in current_locations:
                prev_rating = distance_dict[(x, y)]
                new_loc = (x + dx,y + dy)
                if new_loc not in distance_dict.keys():
                    next_locations.append((x, y))
                    continue

                next_locations.append(new_loc)
                if distance_dict[new_loc] < prev_rating:
                    valid = True

            if valid:
                next_locations.sort()
                nl = tuple(next_locations)
                if nl in locations:
                    continue
                new_score = 0
                for u in nl:
                    new_score += distance_dict[u]
                location_list.append((new_score, nl, count + 1))

list_of_grids = file_as_grid(file_name)

current = []
grids = []

for item in list_of_grids:
    if len(item) > 0:  # Change to `if item not in ("", None):` if keeping 0/False
        current.append(item)
    elif len(current) > 0:
        grids.append(current)
        current = []

grids.append(current)

for grid in grids:
    starts = get_starts(grid)
    ends = get_ends(grid)
    steps = 0
    all_distances = {}
    for start in starts:
        s, dist_dict = search_shortest_route(start, 'S')
        steps += s
    for end in ends:
        s, dist_dict = search_shortest_route(end, '@')
        all_distances.update(dist_dict)
    count1 *= steps
    count2 *= multi_robot_search(starts, ends, all_distances)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))