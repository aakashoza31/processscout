import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 100.0
PLATE_THICKNESS = 10.0
SHELL_THICKNESS = 2.0
RIM_CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 15.0
HOLE_OFFSET_Y = 15.0
HEX_SIDE = 4.0
INNER_WIDTH = PLATE_WIDTH - 2 * SHELL_THICKNESS
INNER_LENGTH = PLATE_LENGTH - 2 * SHELL_THICKNESS
MARGIN = 5.0
HEX_PITCH_X = 3 * HEX_SIDE
HEX_PITCH_Y = 1.73 * HEX_SIDE
HEX_ROW_PITCH = 2 * HEX_PITCH_Y

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
cavity = s3d.at(s3d.box("Cavity", INNER_WIDTH, INNER_LENGTH, PLATE_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(plate, cavity)
s3d.chamfer(plate, RIM_CHAMFER, edges="side")
s3d.hole(plate, HOLE_DIAMETER, on=[(-PLATE_WIDTH / 2 + HOLE_OFFSET_X, -PLATE_LENGTH / 2 + HOLE_OFFSET_Y), (PLATE_WIDTH / 2 - HOLE_OFFSET_X, -PLATE_LENGTH / 2 + HOLE_OFFSET_Y), (-PLATE_WIDTH / 2 + HOLE_OFFSET_X, PLATE_LENGTH / 2 - HOLE_OFFSET_Y), (PLATE_WIDTH / 2 - HOLE_OFFSET_X, PLATE_LENGTH / 2 - HOLE_OFFSET_Y)])
even_tool = s3d.extrude("Even row hex cutters", s3d.polygon(6, 2 * HEX_SIDE), 30)
odd_tool = s3d.extrude("Odd row hex cutters", s3d.polygon(6, 2 * HEX_SIDE), 30)
even_rows = s3d.grid(5, 6, HEX_PITCH_X, HEX_ROW_PITCH).move(x=-5, y=-4.36)
odd_rows = s3d.grid(5, 6, HEX_PITCH_X, HEX_ROW_PITCH).move(x=1, y=2.57)
even_cuts = s3d.at(even_tool, on=even_rows, z=-10)
odd_cuts = s3d.at(odd_tool, on=odd_rows, z=-10)
s3d.cut(plate, even_cuts, odd_cuts)