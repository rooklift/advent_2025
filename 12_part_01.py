def main():

	easy = 0
	hard = 0
	impossible = 0

	sizes = [6, 5, 7, 7, 7, 7]		# Can't be bothered parsing.

	with open("12_input.txt") as infile:
		lines = infile.read().strip().split("\n")[30:]

	for line in lines:

		width, height = [int(s) for s in line.split(":")[0].split("x")]
		counts = [int(s) for s in line.split(":")[1].split()]

		total_size = 0
		large_size = 0

		for i, n in enumerate(counts):
			total_size += n * sizes[i]
			large_size += n * 9

		if total_size > width * height:
			impossible += 1
			continue

		width_rem = width % 3
		height_rem = height % 3

		if large_size <= (width - width_rem) * (height - height_rem):
			easy += 1
			continue

		hard += 1
		continue

	print(f"Easy: {easy}, hard: {hard}, impossible: {impossible}")


main()
input()
