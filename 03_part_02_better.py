def main():
	with open("03_input.txt") as infile:
		lines = [line.strip() for line in infile.read().split("\n") if line.strip()]
	result = 0
	for line in lines:
		result += int(best_string(line, 0, 12))
	print(result)

def best_string(s, start, digits):
	if digits == 0:
		return ""
	for c in "987654321":
		try:
			if digits > 1:
				index = s.index(c, start, -digits + 1)
			else:
				index = s.index(c, start)
			return s[index] + best_string(s, index + 1, digits - 1)
		except ValueError:
			continue

main()
input()
