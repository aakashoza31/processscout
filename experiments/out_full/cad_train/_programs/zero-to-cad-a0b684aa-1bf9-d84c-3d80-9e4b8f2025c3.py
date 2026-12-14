import sand3d as s3d

BRACKET_LENGTH = 80.0
LEG_WIDTH = 20.0
MATERIAL_THICKNESS = 5.0
LENGTH_OUT_OF_PLANE = 60.0
HOLE_DIAMETER = 3.0
HOLE_COUNT_PER_LEG = 4
EDGE_MARGIN = 10.0
CHAMFER_DISTANCE = 0.5

bracket = s3d.extrude("Bracket", s3d.poly([
    (-50, -15),
    (-30, -15),
    (-30, -10),
    (50, -10),
    (50, 10),
    (-30, 10),
    (-30, 15),
    (-50, 15),
]), LENGTH_OUT_OF_PLANE)
s3d.chamfer(bracket, CHAMFER_DISTANCE, angle=45)
spacing = (BRACKET_LENGTH - 2 * EDGE_MARGIN) / (HOLE_COUNT_PER_LEG - 1)
s3d.hole(bracket, HOLE_DIAMETER, on=[
    s3d.Frame((-50, 15, 30), normal=(0, -1, 0)),
    s3d.Frame((-30, 15, 30), normal=(0, -1, 0)),
    s3d.Frame((50, 0, 0), normal=(-1, 0, 0)),
    s3d.Frame((50, 0, 20), normal=(-1, 0, 0)),
    s3d.Frame((50, 0, 40), normal=(-1, 0, 0)),
    s3d.Frame((50, 0, 60), normal=(-1, 0, 0)),
])