def load(filename):
	with open(filename) as infile:
		raw = infile.read().strip()
		range_lines, _ = raw.split("\n\n")
	ranges = []
	for line in range_lines.split("\n"):
		left, right = line.split("-")
		ranges.append((int(left), int(right)))
	return ranges

def merge(rg1, rg2):
	left = min(rg1[0], rg2[0])
	right = max(rg1[1], rg2[1])
	return (left, right)

def overlap(rg1, rg2):
	if rg1[0] > rg2[1]:
		return False
	if rg2[0] > rg1[1]:
		return False
	return True

def improve(orig):
	ranges = sorted(orig)
	ret = ranges[:1]
	for rg in ranges[1:]:
		last = ret[-1]
		if overlap(rg, last):
			ret[-1] = merge(rg, last)
		else:
			ret.append(rg)
	return ret

def main():
	ranges = load("05_input.txt")
	ranges = improve(ranges)
	result = 0
	for rg in ranges:
		result += rg[1] - rg[0] + 1
	print(result)

main()
input()
