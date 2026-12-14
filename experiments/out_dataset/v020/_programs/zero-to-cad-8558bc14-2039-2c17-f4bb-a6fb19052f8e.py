import sand3d as s3d

LEG_THICKNESS = 10.0
LEG_WIDTH = 20.0
VERTICAL_LENGTH = 80.0
HORIZONTAL_LENGTH = 60.0
HOLE_DIAMETER = 5.0
EDGE_MARGIN = 10.0
CHAMFER_DISTANCE = 1.0
ROWS = 4
COLS = 2
SPACING_Y = (VERTICAL_LENGTH - 2 * EDGE_MARGIN) / (ROWS - 1)

plate = s3d.extrude("L_profile", s3d.poly([(-30, -40), (30, -40), (30, -20), (-10, -20), (-10, 40), (-30, 40)]), LEG_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE)
side = s3d.Frame((-10, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(COLS, ROWS, 0, SPACING_Y, on=side).move(y=-30, z=0))