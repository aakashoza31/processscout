import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
LIP_HEIGHT = 8.0
LIP_FRAME = 4.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = BASE_THICKNESS - 1.0
EDGE_FILLET = 1.5
LIP_CHAMFER = 0.8
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLES_PER_ROW = 4
ROWS = 2

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLES_PER_ROW, ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
outer = s3d.extrude("lip", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=LIP_CHAMFER), LIP_HEIGHT)
inner = s3d.extrude("lip opening", s3d.rect(BASE_LENGTH - 2 * LIP_FRAME, BASE_WIDTH - 2 * LIP_FRAME, chamfer=LIP_CHAMFER), LIP_HEIGHT)
s3d.cut(outer, inner)
s3d.at(outer, z=BASE_THICKNESS)
s3d.join(base, outer)