from functools import cache

d = None

def load(filename):
	global d
	d = dict()
	with open(filename) as infile:
		lines = [line for line in infile.read().strip().split("\n")]
	for line in lines:
		tokens = line.split()
		key = tokens[0][:-1]
		d[key] = [token for token in tokens[1:]]

@cache
def paths(key, seen_dac, seen_fft):
	if key == "out":
		return 1 if seen_dac and seen_fft else 0
	if key == "dac":
		seen_dac = True
	if key == "fft":
		seen_fft = True
	ret = 0
	for child in d[key]:
		ret += paths(child, seen_dac, seen_fft)
	return ret

def main():
	load("11_input.txt")
	print(paths("svr", False, False))

main()
input()
