def load(filename):
	with open(filename) as infile:
		raw = infile.read().strip()
		range_lines, id_lines = raw.split("\n\n")
	ranges = []
	for line in range_lines.split("\n"):
		left, right = line.split("-")
		ranges.append((int(left), int(right)))
	ids = []
	for line in id_lines.split("\n"):
		ids.append(int(line))
	return ranges, ids

def main():
	ranges, ids = load("05_input.txt")

	good = 0

	for num in ids:
		for rg in ranges:
			if num >= rg[0] and num <= rg[1]:
				good += 1
				break

	print(good)

main()
input()
