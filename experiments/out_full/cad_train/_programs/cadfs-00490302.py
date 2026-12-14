import sand3d as s3d

PLATE_WIDTH = 75.0
PLATE_HEIGHT = 120.0
PLATE_THICKNESS = 10.0
PLATE_CORNER_RADIUS = 10.0
BODY_WIDTH = PLATE_WIDTH
BODY_HEIGHT = 2 * 29.52
BODY_DEPTH = 40.0
HOLE_RADIUS = 1.5
HOLE_SPACING_FROM_CENTER = 45.0
SLOT_WIDTH = 10.0
SIDE_HOLE_RADIUS = 1.5

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(1, 2, 0, HOLE_SPACING_FROM_CENTER * 2))
body = s3d.at(s3d.box("rear body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH), z=PLATE_THICKNESS)
s3d.join(plate, body)
slots = s3d.at(s3d.box("slots", SLOT_WIDTH, BODY_HEIGHT + 2, BODY_DEPTH + 2), on=[s3d.Frame((-20, 0, PLATE_THICKNESS)), s3d.Frame((0, 0, PLATE_THICKNESS)), s3d.Frame((20, 0, PLATE_THICKNESS))])
s3d.cut(plate, slots)
side_hole = s3d.at(s3d.cylinder("side hole", 2 * SIDE_HOLE_RADIUS, BODY_WIDTH + 2), x=-(BODY_WIDTH + 2) / 2, z=PLATE_THICKNESS + BODY_DEPTH / 2, ry=90)
s3d.cut(plate, side_hole)