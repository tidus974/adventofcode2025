def solve_rotations(lines):
	# Part 1:  How many rotations for 0 
	# Part 2: total rotations
	pos = 50
	part1 = 0
	part2 = 0
	for raw in lines:
		s = raw.strip()
		if not s:
				continue
		dir_char = s[0].upper()
		dist = int(s[1:])
		step = 1 if dir_char == 'R' else -1
		#delta = dist if dir_char == 'R' else -dist
		#new = pos + delta

		# 
		for _ in range(dist):
			pos = (pos + step) % 100
			if pos == 0:
				part2 += 1
		#
		if pos == 0:
			part1 += 1

	return part1, part2

if __name__ == "__main__":
	import sys 
	p1, p2 = solve_rotations(sys.stdin)
	print(p1)
	print(p2)