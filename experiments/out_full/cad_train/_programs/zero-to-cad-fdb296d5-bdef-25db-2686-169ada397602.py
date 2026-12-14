import sand3d as s3d

HORIZONTAL_LEG_LENGTH = 80.0
VERTICAL_LEG_LENGTH = 60.0
LEG_WIDTH = 20.0
WALL_THICKNESS = 3.0
TOTAL_THICKNESS = 10.0
RIB_EXTENSION = LEG_WIDTH - 2 * WALL_THICKNESS
HOLE_DIAMETER = 4.0
HOLE_SPACING = 3.0
CHAMFER_DIST = 0.5

support = s3d.box("LSupportShell", HORIZONTAL_LEG_LENGTH, LEG_WIDTH, TOTAL_THICKNESS)
s3d.chamfer(support, CHAMFER_DIST, angle=45)
pitch = HOLE_DIAMETER + HOLE_SPACING
start_x = WALL_THICKNESS + HOLE_SPACING + HOLE_DIAMETER / 2
first_x = start_x
s3d.hole(support, HOLE_DIAMETER, on=s3d.grid(3, 2, pitch, pitch).move(x=first_x + pitch, y=-pitch / 2))