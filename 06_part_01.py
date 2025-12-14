def make_2d_array(width, height, default = None):
	return [[default for _ in range(height)] for _ in range(width)]

def load(filename):
	with open(filename) as infile:
		lines = infile.read().strip().split("\n")
		height = len(lines)
		width = len(lines[0].split())
	ret = make_2d_array(width, height)
	for y in range(height):
		tokens = lines[y].split()
		for x in range(width):
			token = tokens[x]
			ret[x][y] = token
	return ret, width, height

def main():
	grid, width, height = load("06_input.txt")
	final_result = 0
	for x in range(width):
		oper = grid[x][height - 1]
		result = 0 if oper == "+" else 1
		for y in range(height - 1):
			if oper == "+":
				result += int(grid[x][y])
			else:
				result *= int(grid[x][y])
		final_result += result
	print(final_result)

main()
input()
