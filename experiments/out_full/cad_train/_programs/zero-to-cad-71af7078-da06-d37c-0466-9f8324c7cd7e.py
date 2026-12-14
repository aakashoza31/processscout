import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
WALL_THICKNESS = 2.0
RIM_CHAMFER = 2.0
CUTOUT_DIAMETER = 25.0
CUTOUT_CENTER_OFFSET = 10.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 6.0
HOLE_SPACING = 30.0
HOLE_OFFSET_FROM_CENTER = 15.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0

plate = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.chamfer(plate, RIM_CHAMFER)
cutout_x = -BRACKET_LENGTH / 2 + CUTOUT_CENTER_OFFSET + CUTOUT_DIAMETER / 2
s3d.hole(plate, CUTOUT_DIAMETER, on=(cutout_x, 0))
hole_x = BRACKET_LENGTH / 2 - WALL_THICKNESS - HOLE_OFFSET_FROM_CENTER
holes = s3d.at(s3d.cylinder("blind hole tool", HOLE_DIAMETER, HOLE_DEPTH), x=hole_x, z=BRACKET_THICKNESS - HOLE_DEPTH)
s3d.cut(plate, holes)
relief_count = int((BRACKET_WIDTH - 2 * WALL_THICKNESS) // RIB_SPACING)
start_y = -(relief_count - 1) * RIB_SPACING / 2
reliefs = s3d.at(s3d.box("backside relief tool", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT + WALL_THICKNESS / 2), on=s3d.grid(1, relief_count, 0, RIB_SPACING).move(y=start_y), z=-BRACKET_THICKNESS / 2 + RIB_HEIGHT / 2 - WALL_THICKNESS / 4)
s3d.cut(plate, reliefs)