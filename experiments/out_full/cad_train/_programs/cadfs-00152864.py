import sand3d as s3d

WIDTH = 2 * 3.175
LENGTH = 2 * 17.7165
DEPTH = 12.7
HOLE_RADIUS = 1.8288
HOLE_OFFSET = 14.5415

plate = s3d.box("Part", WIDTH, LENGTH, DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(0, -HOLE_OFFSET), (0, HOLE_OFFSET)])