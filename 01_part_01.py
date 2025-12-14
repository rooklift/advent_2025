with open("01_input.txt") as infile:
	lines = infile.read().split("\n")
	lines = [line for line in lines if line.strip()]

dial = 50
hits = 0

for line in lines:
	sign = -1 if line[0] == "L" else 1
	val = int(line[1:]) * sign

	dial += val
	dial %= 100

	if dial == 0:
		hits += 1

print(hits)
input()
