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
	grid, width, height = load("07_input.txt")
	splits = 0
	for y in range(1, height):
		for x in range(width):
			if grid[x][y] == "^" and grid[x][y - 1] == "|":
				grid[x - 1][y] = "|"
				grid[x + 1][y] = "|"
				splits += 1
			if grid[x][y] == "." and grid[x][y - 1] == "|":
				grid[x][y] = "|"
			if grid[x][y] == "." and grid[x][y - 1] == "S":
				grid[x][y] = "|"
	print(splits)

main()
input()
