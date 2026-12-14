import sand3d as s3d

WIDTH = 1447.8
HEIGHT = 1066.8
DEPTH = 177.8
CUT_DEPTH = 38.1
HOLE_DIAMETER = 25.4
SLOT_RADIUS = 12.7
SLOT_CENTER_OFFSET = 95.25
HOLE_Z = 88.9
EDGE_OFFSET = 25.4

body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
slot_width = WIDTH / 2 - SLOT_CENTER_OFFSET
left_box = s3d.at(s3d.box("left straight recess", slot_width, CUT_DEPTH, DEPTH), x=-WIDTH / 2 + slot_width / 2, y=-HEIGHT / 2 + CUT_DEPTH / 2)
right_box = s3d.at(s3d.box("right straight recess", slot_width, CUT_DEPTH, DEPTH), x=WIDTH / 2 - slot_width / 2, y=-HEIGHT / 2 + CUT_DEPTH / 2)
left_round = s3d.at(s3d.cylinder("left rounded end", 2 * SLOT_RADIUS, CUT_DEPTH), x=-WIDTH / 2 + SLOT_CENTER_OFFSET, y=-HEIGHT / 2 + CUT_DEPTH, z=DEPTH / 2, rx=90)
right_round = s3d.at(s3d.cylinder("right rounded end", 2 * SLOT_RADIUS, CUT_DEPTH), x=WIDTH / 2 - SLOT_CENTER_OFFSET, y=-HEIGHT / 2 + CUT_DEPTH, z=DEPTH / 2, rx=90)
s3d.cut(body, left_box, right_box, left_round, right_round)
holes = s3d.at(s3d.cylinder("end holes", HOLE_DIAMETER, CUT_DEPTH), x=WIDTH / 2 - CUT_DEPTH / 2, y=HEIGHT / 2 - EDGE_OFFSET, z=HOLE_Z, ry=90)
other_hole = s3d.copy(holes)
other_hole = s3d.at(other_hole, y=-HEIGHT / 2 + EDGE_OFFSET)
s3d.cut(body, holes, other_hole)