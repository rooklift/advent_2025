def load(filename):
	with open(filename) as infile:
		lines = infile.read().strip().split("\n")
	ret = []
	for line in lines:
		x, y, z = line.split(",")
		ret.append((int(x), int(y), int(z)))
	return ret

def dist(a, b):
	dx = a[0] - b[0]
	dy = a[1] - b[1]
	dz = a[2] - b[2]
	return (dx * dx + dy * dy + dz * dz) ** 0.5

def main():
	points = load("08_input.txt")
	dists = []											# i, j, dist (i and j are indices in the points list)
	for i in range(len(points)):
		for j in range(i + 1, len(points)):
			d = dist(points[i], points[j])
			dists.append((i, j, d))
	dists.sort(key = lambda o : o[2])
	sets = [set([n]) for n in range(len(points))]		# Start with 1000 sets each having 1 member.
	membership = [n for n in range(len(points))]		# Also keep track of the membership of each object.
	for iteration, o in enumerate(dists):
		i, j, d = o
		set1_id = membership[i]
		set2_id = membership[j]
		if set1_id != set2_id:
			sets[set1_id].update(sets[set2_id])
			for o_id in sets[set1_id]:
				membership[o_id] = set1_id
			if len(sets[set1_id]) == len(points):
				print("Part 2:", points[i][0] * points[j][0])
				break
		if iteration == 999:
			set_sizes = [len(s) for s in sets]
			set_sizes.sort(reverse = True)
			print("Part 1:", set_sizes[0] * set_sizes[1] * set_sizes[2])
	print("Done")

main()
input()
