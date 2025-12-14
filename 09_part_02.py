class Point:
	def __init__(self, x, y):
		self.x = x
		self.y = y

class Line:
	def __init__(self, x1, y1, x2, y2):
		self.x1 = x1
		self.y1 = y1
		self.x2 = x2
		self.y2 = y2

class Rect:
	def __init__(self, x1, y1, x2, y2):
		self.x1 = min(x1, x2)
		self.y1 = min(y1, y2)
		self.x2 = max(x1, x2)
		self.y2 = max(y1, y2)

	def area(self):
		dx = self.x2 - self.x1
		dy = self.y2 - self.y1
		return (dx + 1) * (dy + 1)

	def compatible(self, line):
		if line.x1 <= self.x1 and line.x2 <= self.x1:		# Left side of rect
			return True
		if line.x1 >= self.x2 and line.x2 >= self.x2:		# Right side of rect
			return True
		if line.y1 <= self.y1 and line.y2 <= self.y1:		# Top side of rect
			return True
		if line.y1 >= self.y2 and line.y2 >= self.y2:		# Bottom side of rect
			return True
		return False

def load(filename):
	with open(filename) as infile:
		lines = infile.read().strip().split("\n")
	ret = []
	for line in lines:
		x, y = line.split(",")
		ret.append(Point(int(x), int(y)))
	return ret

def lines_from_points(points):
	lines = []
	for i in range(len(points) - 1):
		lines.append(Line(points[i].x, points[i].y, points[i + 1].x, points[i + 1].y))
	lines.append(Line(points[-1].x, points[-1].y, points[0].x, points[0].y))
	return lines

def rects_from_points(points):
	rects = []
	for i in range(len(points)):
		for j in range(i + 1, len(points)):
			rects.append(Rect(points[i].x, points[i].y, points[j].x, points[j].y))
	return rects

def main():
	points = load("09_input.txt")
	lines = lines_from_points(points)
	rects = rects_from_points(points)
	rects.sort(key = lambda o : o.area(), reverse = True)
	for rect in rects:
		ok = True
		for line in lines:
			if not rect.compatible(line):
				ok = False
				break
		if ok:
			print(rect.area())
			break

# Our solution assumes the biggest rect that isn't violated by a line will be inside the
# shape and not outside it, which seems very likely. We also don't consider the case where
# 2 parallel lines touch (i.e. are offset by 1), in which case they might not prevent a
# rect from being valid.

main()
input()
