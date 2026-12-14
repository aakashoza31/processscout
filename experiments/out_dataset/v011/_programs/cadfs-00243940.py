import sand3d as s3d

PLATE_LENGTH = 45.0
PLATE_WIDTH = 45.0
PLATE_THICKNESS = 3.0
HINGE_CENTER_X = -10.5
HINGE_CENTER_Y = 11.0
HINGE_OUTER_RADIUS = 10.5
HINGE_INNER_RADIUS = 7.5
HINGE_LENGTH = 45.0
HOLE_SPACING = 33.0
CORNER_HOLE_RADIUS = 2.5
CENTER_HOLE_RADIUS = 8.0
HOLE_DEPTH = 10.0

plate = s3d.at(s3d.box("Bracket", PLATE_LENGTH, PLATE_THICKNESS, PLATE_WIDTH), x=10.5, y=-9.25)
hinge = s3d.at(s3d.tube("Hinge", 2 * HINGE_OUTER_RADIUS, 2 * HINGE_INNER_RADIUS, HINGE_LENGTH), x=-22.5, y=0.25)
clip = s3d.at(s3d.box("Upper half", 4 * HINGE_OUTER_RADIUS, HINGE_OUTER_RADIUS, HINGE_LENGTH + 2), x=-22.5, y=5.5, z=-1)
s3d.intersect(hinge, clip)
front = plate.face("-Y")
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS, depth=HOLE_DEPTH, on=front.move(x=10.5, y=22.5))
s3d.hole(plate, 2 * CORNER_HOLE_RADIUS, depth=HOLE_DEPTH, on=front.move(x=-6, y=6))
s3d.hole(plate, 2 * CORNER_HOLE_RADIUS, depth=HOLE_DEPTH, on=front.move(x=27, y=6))
s3d.hole(plate, 2 * CORNER_HOLE_RADIUS, depth=HOLE_DEPTH, on=front.move(x=-6, y=39))
s3d.hole(plate, 2 * CORNER_HOLE_RADIUS, depth=HOLE_DEPTH, on=front.move(x=27, y=39))