import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 8.0
HEX_DIAMETER = 70.0
BORDER_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 30.0
FILLET_BASE_EDGE = 2.0
CHAMFER_BORDER_EDGE = 0.5
POCKET_LENGTH = 30.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 4.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_BASE_EDGE), BASE_THICKNESS)
border = s3d.at(s3d.extrude("hexagonal border", s3d.polygon(6, HEX_DIAMETER), BORDER_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(border, CHAMFER_BORDER_EDGE, edges="top")
base = s3d.join(base, border)
base = s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=s3d.Frame((0, 0, BASE_THICKNESS + BORDER_HEIGHT)))
base = s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))