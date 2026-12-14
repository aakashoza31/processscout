import sand3d as s3d

OUTER_DIAMETER = 62.5
BODY_HEIGHT = 62.0
MOUNT_HOLE_RADIUS = 2.65
MOUNT_X = 19.0
MOUNT_Y = 15.0
FLAT_X = 27.05
FLAT_DEPTH = 55.0
SIDE_HOLE_RADIUS = 14.3
SIDE_HOLE_HEIGHT = 43.3
SIDE_HOLE_DEPTH = 25.0

body = s3d.cylinder("Body", OUTER_DIAMETER, BODY_HEIGHT)
s3d.hole(body, 2 * MOUNT_HOLE_RADIUS, on=s3d.grid(2, 2, 2 * MOUNT_X, 2 * MOUNT_Y))
relief = s3d.box("Side relief", OUTER_DIAMETER + 2, OUTER_DIAMETER / 2 - FLAT_X + 2, FLAT_DEPTH)
relief = s3d.at(relief, y=-OUTER_DIAMETER / 2 + (OUTER_DIAMETER / 2 - FLAT_X) / 2, z=FLAT_DEPTH / 2)
s3d.cut(body, relief)
bore = s3d.cylinder("Side bore", 2 * SIDE_HOLE_RADIUS, SIDE_HOLE_DEPTH)
bore = s3d.at(bore, rx=90, y=-OUTER_DIAMETER / 2 - 1 + SIDE_HOLE_DEPTH, z=SIDE_HOLE_HEIGHT)
s3d.cut(body, bore)