import math

def new_hits(i, n):

	assert(i >= 0 and i < 100)

	# Given a starting value i, adding n, in modulus 100,
	# how many times does it touch 0?

	ret = abs(n) // 100			# Whole rotations of the dial.

	n = int(math.fmod(n, 100))	# Like % modulus but negative values stay negative (like in Node).

	if i == 0:
		pass					# No value of n can generate another click.
	elif i + n <= 0:
		ret += 1
	elif i + n >= 100:
		ret += 1

	return ret

# -------------------------------------

with open("01_input.txt") as infile:
	lines = infile.read().split("\n")
	lines = [line for line in lines if line.strip()]

dial = 50
hits = 0

for line in lines:
	sign = -1 if line[0] == "L" else 1
	val = int(line[1:]) * sign
	hits += new_hits(dial, val)
	dial += val
	dial %= 100

print(hits)
input()
