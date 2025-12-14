with open("06_input.txt") as infile:
	lines = infile.read().strip().split("\n")

opers = lines[-1].split()

final_result = 0
block = 0
oper = opers[0]
result = 0 if oper == "+" else 1

for x in range(len(lines[0])):

	if lines[0][x] == " " and lines[1][x] == " " and lines[2][x] == " " and lines[3][x] == " ":
		final_result += result
		block += 1
		oper = opers[block]
		result = 0 if oper == "+" else 1
		continue

	built = ""
	for y in range(4):
		built += lines[y][x]

	if oper == "+":
		result += int(built)
	else:
		result *= int(built)

final_result += result
print(final_result)
