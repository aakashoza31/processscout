import sand3d as s3d

OUTER_WIDTH = 159.0
OUTER_HEIGHT = 129.0
DEPTH = 60.0
OUTER_CORNER_RADIUS = 5.0
WALL_THICKNESS = 1.0
OPENING_1_WIDTH = 110.0
OPENING_1_HEIGHT = 93.0
OPENING_1_CENTER_X = 14.11
OPENING_1_CENTER_Y = -2.76
OPENING_2_WIDTH = 95.0
OPENING_2_HEIGHT = 115.0
OPENING_2_CENTER_X = 14.11
OPENING_2_CENTER_Y = -2.76
SMALL_HOLE_DIAMETER = 3.505
LARGE_HOLE_RADIUS = 10.0
LARGE_HOLE_DEPTH = 10.0
INNER_CORNER_RADIUS = 5.0
PART_CENTER_X = 5.11
PART_CENTER_Y = -2.76

outer = s3d.box("enclosure", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
s3d.fillet(outer, OUTER_CORNER_RADIUS, edges="all")
cut_depth = DEPTH - WALL_THICKNESS + 2.0
opening_one = s3d.at(s3d.box("opening one", OPENING_1_WIDTH, OPENING_1_HEIGHT, cut_depth), x=OPENING_1_CENTER_X - PART_CENTER_X, y=OPENING_1_CENTER_Y - PART_CENTER_Y, z=WALL_THICKNESS)
s3d.fillet(opening_one, INNER_CORNER_RADIUS, edges="all")
opening_two = s3d.at(s3d.box("opening two", OPENING_2_WIDTH, OPENING_2_HEIGHT, cut_depth), x=OPENING_2_CENTER_X - PART_CENTER_X, y=OPENING_2_CENTER_Y - PART_CENTER_Y, z=WALL_THICKNESS)
s3d.fillet(opening_two, INNER_CORNER_RADIUS, edges="all")
s3d.cut(outer, opening_one, opening_two)
s3d.hole(outer, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 2, 105.0, 105.0))
large_holes = s3d.ring(2, 32.0, start=90, angle=180).move(x=-61.5)
s3d.hole(outer, LARGE_HOLE_RADIUS * 2, on=large_holes, depth=LARGE_HOLE_DEPTH)