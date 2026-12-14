import sand3d as s3d

OUTER_RADIUS = 40.0
THICKNESS = 10.0
INNER_RADIUS = OUTER_RADIUS - THICKNESS
HEIGHT = 60.0
PIN_RADIUS = 6.0
PIN_LENGTH = 30.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3
BOOLEAN_OVERLAP = THICKNESS * 0.001
CUTTER_EXTRA_DEPTH = THICKNESS * 0.2

bracket = s3d.tube("bracket", OUTER_RADIUS * 2, INNER_RADIUS * 2, HEIGHT)
pin_x = INNER_RADIUS + PIN_RADIUS - THICKNESS / 10
pin = s3d.at(s3d.cylinder("pin", PIN_RADIUS * 2, PIN_LENGTH), x=pin_x, z=HEIGHT / 2)
s3d.join(bracket, pin)
hole_depth = THICKNESS + CUTTER_EXTRA_DEPTH
hole_tool = s3d.at(s3d.cylinder("hole cutter", HOLE_DIAMETER, hole_depth), x=OUTER_RADIUS - hole_depth / 2, z=HEIGHT / 2 - HOLE_SPACING)
hole_tool = s3d.transform(hole_tool, ry=90)
s3d.cut(bracket, s3d.at(hole_tool, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING)))