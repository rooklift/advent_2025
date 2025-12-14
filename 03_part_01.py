def main():
	with open("03_input.txt") as infile:
		lines = [line.strip() for line in infile.read().split("\n") if line.strip()]
	result = 0
	for line in lines:
		result += score(line)
	print(result)

def score(s):
	for c1 in "987654321":
		try:
			i1 = s[:-1].index(c1)
			break
		except ValueError:
			continue
	for c2 in "987654321":
		try:
			i2 = s.index(c2, i1 + 1)
			break
		except ValueError:
			continue
	return int(s[i1] + s[i2])

main()
input()
