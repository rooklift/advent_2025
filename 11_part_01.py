def load(filename):
	ret = dict()
	with open(filename) as infile:
		lines = [line for line in infile.read().strip().split("\n")]
	for line in lines:
		tokens = line.split()
		key = tokens[0][:-1]
		ret[key] = [token for token in tokens[1:]]
	return ret

def main():

	d = load("11_input.txt")

	paths = {key: 0 for key in d}
	paths["out"] = 1

	outstanding = {key: len(d[key]) for key in d}
	outstanding["out"] = 0

	todo = []
	for key in d:
		for child in d[key]:
			todo.append((key, child))

	# ----------------------------------------

	while outstanding["you"] > 0:
		for i in range(len(todo) - 1, -1, -1):
			parent, child = todo[i]
			if outstanding[child] == 0:
				paths[parent] += paths[child]
				outstanding[parent] -= 1
				todo.pop(i)

	print(paths["you"])

main()
input()
