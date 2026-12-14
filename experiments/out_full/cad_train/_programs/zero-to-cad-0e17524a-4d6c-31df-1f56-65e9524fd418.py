import sand3d as s3d

VERTICAL_LEG_LENGTH = 80.0
HORIZONTAL_LEG_LENGTH = 60.0
THICKNESS = 10.0
BRACKET_DEPTH = 30.0
THROUGH_HOLE_DIAMETER = 4.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 12.0
CHAMFER_SIZE = 0.5

bracket = s3d.extrude("L bracket", s3d.poly([(-35, -40), (-35, 40), (-25, 40), (-25, 30), (35, 30), (35, -30), (-25, -30), (-25, -40)], chamfer=CHAMFER_SIZE), BRACKET_DEPTH)
s3d.hole(bracket, THROUGH_HOLE_DIAMETER, depth=THICKNESS + 2 * CHAMFER_SIZE, on=s3d.Frame((30, 0, 15), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(bracket, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH + CHAMFER_SIZE, on=s3d.Frame((-30, 40, 15), normal=(0, 1, 0), up=(0, 0, 1)))