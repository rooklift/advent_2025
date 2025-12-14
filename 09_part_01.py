def load(filename):
	with open(filename) as infile:
		lines = infile.read().strip().split("\n")
	ret = []
	for line in lines:
		x, y = line.split(",")
		ret.append((int(x), int(y)))
	return ret

def rect_area(p1, p2):
	dx = abs(p2[0] - p1[0])
	dy = abs(p2[1] - p1[1])
	return (dx + 1) * (dy + 1)

def main():
	points = load("09_input.txt")
	best = 0
	for i in range(len(points)):
		for j in range(i + 1, len(points)):
			area = rect_area(points[i], points[j])
			if area > best:
				best = area
	print(best)

main()
input()
