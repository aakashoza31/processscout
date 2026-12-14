import sand3d as s3d

BRACKET_WIDTH = 60.0
BRACKET_HEIGHT = 30.0
BRACKET_THICKNESS = 5.0
RIB_WIDTH = 3.0
RIB_HEIGHT = BRACKET_THICKNESS
RIB_EXTENSION = 4.0
RIB_SPACING = 8.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 3.2
HOLE_PATTERN_RADIUS = 15.0
HOLE_COUNT = 6

plate = s3d.box("bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
x_ribs = s3d.at(s3d.box("x rib", RIB_EXTENSION, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 4, 0, RIB_SPACING).move(x=BRACKET_WIDTH / 2 + RIB_EXTENSION / 2), z=0)
x_ribs_other = s3d.at(s3d.box("x rib", RIB_EXTENSION, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 4, 0, RIB_SPACING).move(x=-BRACKET_WIDTH / 2 - RIB_EXTENSION / 2), z=0)
y_ribs = s3d.at(s3d.box("y rib", RIB_WIDTH, RIB_EXTENSION, RIB_HEIGHT), on=s3d.grid(8, 1, RIB_SPACING, 0).move(y=BRACKET_HEIGHT / 2 + RIB_EXTENSION / 2), z=0)
y_ribs_other = s3d.at(s3d.box("y rib", RIB_WIDTH, RIB_EXTENSION, RIB_HEIGHT), on=s3d.grid(8, 1, RIB_SPACING, 0).move(y=-BRACKET_HEIGHT / 2 - RIB_EXTENSION / 2), z=0)
s3d.join(plate, x_ribs, x_ribs_other, y_ribs, y_ribs_other)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))