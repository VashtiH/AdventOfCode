from utility import file_as_grid
from collections import deque
import heapq

# Set this to toggle between test input and puzzle input
test = True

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

def get_possible_moves(grid, x, y):
    up, down, left, right = None, None, None, None
    if y > 0 and grid[y - 1][x] in ".S":
        up = (x, y - 1)
    if y < len(grid) - 1 and grid[y + 1][x] in ".S":
        down = (x, y + 1)
    if x > 0 and grid[y][x - 1] in ".S":
        left = (x - 1, y)
    if x < len(grid[y]) - 1 and grid[y][x + 1] in ".S":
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

def search_shortest_route():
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
        if grid[y][x] == 'S':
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

def end_state(positions):
    is_endpoint = True
    for x, y in positions:
        if grid[y][x] != 'S':
            is_endpoint = False
            break
    return is_endpoint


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
    steps = 0
    all_distance_dicts = {}
    for start in starts:
        s, dist_dict = search_shortest_route()
        steps += s
        for x, y in dist_dict.keys():
            if grid[y][x] == 'S':
                dist_dict[(x, y)] = 0
            elif s > dist_dict[(x, y)]:
                dist_dict[(x, y)] = s - dist_dict[(x, y)]
            else:
                dist_dict[(x, y)] = s + dist_dict[(x, y)]
        all_distance_dicts |= dist_dict
    count1 *= steps
    distances = {starts: 0}
    queue = deque([starts])
    while queue:
        current_positions = queue.popleft()
        ups, downs, lefts, rights = get_all_next_moves(grid, current_positions)
        if end_state(current_positions):
            count2 *= distances[current_positions]
            print("Found!")
            break
        for next_positions in [ups, downs, lefts, rights]:
            if next_positions not in distances.keys():
                distances[next_positions] = distances[current_positions] + 1
                queue.append(next_positions)
    print('\n')



print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))