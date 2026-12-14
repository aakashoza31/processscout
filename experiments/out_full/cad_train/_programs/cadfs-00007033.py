import sand3d as s3d

OUTER_WIDTH = 57.0992
OUTER_DEPTH = 61.7601
HEIGHT = 15.0749
WALL = 1.016
FLOOR = 1.7399
CORNER_RADIUS = 1.27
HOLE_DIAMETER = 3.4925
HOLE_DEPTH = 1.8415

# Hole centers are the four original tray positions expressed about its centered bounding box.
HOLE_CENTERS = [(0, -28.46), (0, -15.47), (0, 15.47), (0, 28.46)]

tray = s3d.extrude("Tray", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=CORNER_RADIUS), HEIGHT)
inside = s3d.extrude("Interior", s3d.rect(OUTER_WIDTH - 2 * WALL, OUTER_DEPTH - 2 * WALL, r=CORNER_RADIUS), HEIGHT - FLOOR)
s3d.at(inside, z=FLOOR)
s3d.cut(tray, inside)
s3d.hole(tray, HOLE_DIAMETER, depth=HOLE_DEPTH, on=HOLE_CENTERS)