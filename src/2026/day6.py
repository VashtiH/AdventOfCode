from utility import file_as_list
from collections import deque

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

# Gets all distances from a given light and saves them in a cache
def get_distances(start, grid, cache):
    # If there's already a distance dictionary for a light...
    if start in cache:
        # Return that dictionary
        return cache[start]
    # Initialize a dictionary of all lights and their distances starting from the current one with distance 0
    distance_dict = {start: 0}
    # Initialize search queue
    queue = deque([start])
    # While the search queue is not empty...
    while queue:
        # Get the oldest added value
        current = queue.popleft()
        # For each light connected to the current light...
        for next_light in grid.get(current):
            # If we don't already know the distance for this light from the starting light...
            if next_light not in distance_dict:
                # The distance for this light is the current distance + 1
                distance_dict[next_light] = distance_dict[current] + 1
                # Add the light to the queue
                queue.append(next_light)
    # Saves the calculated distances in a cache
    cache[start] = distance_dict
    # Returns the dictionary of all distances from the given light
    return distance_dict

# Read the file into a list of strings
list_of_strings = file_as_list(file_name)

# Initializes the grid of lights and connections
grid = {}
# Initializes a cache of distance dictionaries
saved_distances = {}

# For each list of connections...
for line in list_of_strings:
    # The line is split into a point and its connected neighbors
    point, neighbors = line.split("-", 1)
    # For each neighbor a light is connected to...
    for neighbor in neighbors.split(","):
        # Add a connection from the point to the neighbor
        grid.setdefault(int(point), set()).add(int(neighbor))
        # Add a conncetion from the neighbor to the point
        grid.setdefault(int(neighbor), set()).add(int(point))

# Initialize the best distance value
best_distance = 0
# For each light...
for light in grid.keys():
    # Get a dictionary of the distances for all other lights from this light
    distances = get_distances(light, grid, saved_distances)
    # Find the max distance for any light from this one
    max_distance = max(distances.values())
    # If there's no best distance yet or the max distance is less than the best distance...
    if best_distance == 0 or max_distance < best_distance:
        # The max distance is the new best distance
        best_distance = max_distance
        # Set the identified light as potential center
        count1 = light

# Corners will be wherever there are only two neighbors
corners = [point for point, neighbors in grid.items() if len(neighbors) == 2]
# Initialize the top left corner
top_left = None
top_left_sum = 0
# For each corner...
for corner in corners:
    # Initialize the set to store results
    results = set()
    # For each anchor...
    for anchor, (x, y) in anchors:
            # Take the distance that the anchor is from the 0th coordinate and subtract the distance from the corner to the anchor
            results.add(x + y - saved_distances[corner].get(anchor))
    # If all values are the same...
    if len(results) == 1:
        # This is the top left corner; stop checking
        top_left = corner
        top_left_sum = results.pop()
        break
# Initialize the top right corner
top_right = None
top_right_diff = 0
# For each corner...
for corner in corners:
    # Initialize the set to store results
    results = set()
    # For each anchor...
    for anchor, (x, y) in anchors:
        # Take the y distance, subtract the x distance, and add the distance from the corner to the anchor
        results.add(y - x + saved_distances[corner].get(anchor))
    # If all values are the same...
    if len(results) == 1:
        # This is the top right corner; stop checking
        top_right = corner
        top_right_diff = results.pop()
        break

# Get the distance between corners
corner_span = saved_distances[top_left].get(top_right)
# Get leftmost X value
left_x = (top_left_sum + top_right_diff - corner_span) // 2
# Get the rightmost X value
top_y = top_left_sum - left_x
# Get the highest Y value
right_x = left_x + corner_span
# Get the X and Y values with math (I don't remember where I found these formulas)
x = (saved_distances[top_left].get(target_point) + left_x + top_y - right_x + top_y + saved_distances[top_right].get(target_point)) // 2
y = right_x - top_y - saved_distances[top_right].get(target_point) + x

# Part 2 answer is the x and y coordinates of the target light
count2 = str(x) + "," + str(y)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))