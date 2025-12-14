def main():
	with open("03_input.txt") as infile:
		lines = [line.strip() for line in infile.read().split("\n") if line.strip()]
	result = 0
	for line in lines:
		result += score(line)
	print(result)

def score(s):
	built = ""
	index = -1
	while len(built) < 12:
		digits = 12 - len(built)
		index = best_start_index(s, index + 1, digits)
		built += s[index]
	return int(built)

def best_start_index(s, start, digits):
	for c in "987654321":
		try:
			if digits == 1:					# Edge case breaks with -digits + 1
				return s.index(c, start)
			else:
				return s.index(c, start, -digits + 1)
		except ValueError:
			continue
	assert(False)

main()
input()
