def does_repeat(s, split_size):
	assert(len(s) % split_size == 0)
	test = s[:split_size]
	for i in range(split_size, len(s), split_size):
		foo = s[i : i + split_size]
		if foo != test:
			return False
	return True

def is_invalid_p1(n):
	s = str(n)
	split_size = len(s) // 2
	if split_size > 0 and len(s) % split_size == 0:
		return does_repeat(s, split_size)
	return False

def is_invalid_p2(n):
	s = str(n)
	for split_size in range(1, len(s) // 2 + 1):
		if len(s) % split_size == 0:
			if does_repeat(s, split_size):
				return True
	return False

with open("02_input.txt") as infile:
	raw = infile.read()

parts = raw.split(",")

result_p1 = 0
result_p2 = 0

for part in parts:
	left, right = [int(s) for s in part.split("-")]
	for n in range(left, right + 1):
		if is_invalid_p1(n):
			result_p1 += n
		if is_invalid_p2(n):
			result_p2 += n

print("Part 1:", result_p1)
print("Part 2:", result_p2)

input()
