class Machine:
	def __init__(self, line):
		tokens = line.split()
		button_tokens = tokens[1:-1]
		self.goal = goal_as_number(tokens[0])
		self.buttons = []
		for token in button_tokens:
			self.buttons.append(button_as_number(token))

def goal_as_number(s):								# REVERSED, e.g. consider [#..#####] to be the binary number 11111001:
	s = s.replace(".", "0").replace("#", "1")
	return int(s[-2:0:-1], 2)

def button_as_number(s):
	button = [int(c) for c in s[1:-1].split(",")]
	val = 0
	for i in button:
		val += 2 ** i
	return val

def load(filename):
	with open(filename) as infile:
		lines = [line.strip() for line in infile.read().strip().split("\n")]
	return [Machine(line) for line in lines]

def main():
	machines = load("10_input.txt")
	result = 0
	for machine in machines:
		result += solve(machine)
	print(result)

def solve(machine):
	for steps in range(0, 11):
		if solution_exists(0, machine.goal, machine.buttons, steps, 0):
			return steps
	assert(False)

def solution_exists_naive(state, goal, buttons, limit):
	if limit == 0:
		return state == goal
	for b in buttons:
		if solution_exists(state ^ b, goal, buttons, limit - 1):
			return True
	return False

# The above is sub-optimal because we consider different orders of pressing
# the same buttons, but XOR won't care about the order of the presses.

def solution_exists(state, goal, buttons, limit, start_i):
	if limit == 0:
		return state == goal
	for i in range(start_i, len(buttons)):
		if solution_exists(state ^ buttons[i], goal, buttons, limit - 1, i + 1):
			return True
	return False

# Note that pressing a button twice is never useful which is why we can use i + 1
# when calling the next recurse. Any optimal solution will have each button pressed
# at most once.

main()
input()
