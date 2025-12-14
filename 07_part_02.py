from functools import cache

grid = None

def make_2d_array(width, height, default = None):
	return [[default for _ in range(height)] for _ in range(width)]

def load(filename):
	with open(filename) as infile:
		lines = infile.read().strip().split("\n")
	height = len(lines)
	width = len(lines[0])
	ret = make_2d_array(width, height)
	for y in range(height):
		for x in range(width):
			c = lines[y][x]
			ret[x][y] = c
	return ret, width, height

def main():
	global grid
	grid, width, height = load("07_input.txt")
	for i in range(width):
		if grid[i][0] == "S":
			x = i
			break
	y = 0
	print(count_paths(x, y))

@cache
def count_paths(x, y):
	if grid[x][y] == "^":
		return count_paths(x - 1, y) + count_paths(x + 1, y)
	if y == len(grid[0]) - 1:
		return 1
	return count_paths(x, y + 1)

main()
input()
