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

def reachable(grid, x, y):
	width = len(grid)
	height = len(grid[0])
	blockers = 0
	for i in range(x - 1, x + 2):
		for j in range(y - 1, y + 2):
			if i >= 0 and i < width and j >= 0 and j < height and (i != x or j != y) and grid[i][j] == "@":
				blockers += 1
	return blockers < 4

def main():
	grid, width, height = load("04_input.txt")
	result = 0
	while True:
		acted = False
		for x in range(width):
			for y in range(height):
				if grid[x][y] == "@" and reachable(grid, x, y):
					result += 1
					grid[x][y] = "."
					acted = True
		if not acted:
			break
	print(result)

main()
input()
