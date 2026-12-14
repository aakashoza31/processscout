import sand3d as s3d

OUTER_DIAMETER = 80.0
BORDER_WIDTH = 10.0
BORDER_HEIGHT = 5.0
BASE_THICKNESS = 3.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - BORDER_WIDTH

plate = s3d.cylinder("Vent cover", OUTER_DIAMETER, BASE_THICKNESS)
rim = s3d.at(s3d.tube("Raised border", OUTER_DIAMETER, inner_radius * 2, BORDER_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, rim)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=-2 * HOLE_SPACING))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(y=-HOLE_SPACING))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(y=HOLE_SPACING))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=2 * HOLE_SPACING))
s3d.fillet(plate, FILLET_RADIUS, edges="top")