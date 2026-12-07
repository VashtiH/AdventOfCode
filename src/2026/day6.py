from utility import file_as_list
from collections import defaultdict, deque

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day6_test.txt'
    anchors = [(1, (11, 20)), (2, (10, 22)), (3, (12, 20))]
    target_point = 7
else:
    file_name = 'input\\day6.txt'
    anchors = [(1, (47, 30)), (2, (29, 59)), (3, (56, 35))]
    target_point = 2026

# Part 1 count
count1 = 0
# Part 2 count
count2 = ""

def get_distances(start, grid):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        curr = queue.popleft()
        next_dist = distances[curr] + 1
        for next in grid.get(curr, ()):
            if next not in distances:
                distances[next] = next_dist
                queue.append(next)
    return distances

def get_cached_dist(point, distance, cache, grid):
    if point not in cache:
        cache[point] = get_distances(point, grid)
    return cache[point].get(distance, 9999)


list_of_strings = file_as_list(file_name)

grid = defaultdict(set)

for line in list_of_strings:
    point, neighbors = line.split("-", 1)
    for neighbor in neighbors.split(","):
        grid[int(point)].add(int(neighbor))
        grid[int(neighbor)].add(int(point))

best = 9999
center = -1
for start in grid.keys():
    distances = get_distances(start, grid)
    ecc = 9999 if len(distances) < len(grid.keys()) else max(distances.values())
    if ecc < best:
        best = ecc
        center = start
count1 = center

dist_cache = {}
corners = [point for point, neighbors in grid.items() if len(neighbors) == 2]
top_left = None
for corner in corners:
    results = {x + y - get_cached_dist(corner, target, dist_cache, grid) for target, (y, x) in anchors}
    if len(results) == 1:
        top_left = corner
        break
top_right = None
for corner in corners:
    results = {x - y + get_cached_dist(corner, target, dist_cache, grid) for target, (y, x) in anchors}
    if len(results) == 1:
        top_right = corner
        break

top_left_sum = (anchors[0][1][1] + anchors[0][1][0]) - get_cached_dist(top_left, anchors[0][0], dist_cache, grid)
top_right_diff = (anchors[0][1][1] - anchors[0][1][0]) + get_cached_dist(top_right, anchors[0][0], dist_cache, grid)
corner_span = get_cached_dist(top_left, top_right, dist_cache, grid)
tl_x = (top_left_sum + top_right_diff - corner_span) // 2
tl_y = top_left_sum - tl_x
tr_y = tl_y
tr_x = tl_x + corner_span
tl_dist = get_cached_dist(top_left, target_point, dist_cache, grid)
tr_dist = get_cached_dist(top_right, target_point, dist_cache, grid)
y = (tl_dist + tl_x + tl_y - tr_x + tr_y + tr_dist) // 2
x = tr_x - tr_y - tr_dist + y
count2 = str(y) + "," + str(x)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))