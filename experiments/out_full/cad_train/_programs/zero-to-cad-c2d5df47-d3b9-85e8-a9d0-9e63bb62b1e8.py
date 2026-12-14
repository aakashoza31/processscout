import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
FLANGE_THICKNESS = 6.0
FLANGE_HEIGHT = 30.0
GUSSET_THICKNESS = 4.0
HOLE_CLEARANCE = 5.0
BLIND_HOLE_DEPTH = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
CHAMFER_DIST = 1.0
HOLE_COUNT_X = 2
HOLE_COUNT_Y = 2
GUSSET_RUN = (BASE_LENGTH + FLANGE_THICKNESS) / 2
HOLE_RADIUS = HOLE_CLEARANCE / 2

base = s3d.at(s3d.box("ParametricBracket", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), x=-1.5, y=-1, z=19)
flange = s3d.extrude("flange", s3d.rect(BASE_LENGTH, FLANGE_THICKNESS), FLANGE_HEIGHT)
flange = s3d.chamfer(flange, CHAMFER_DIST, angle=45)
flange = s3d.at(flange, x=-1.5, y=22, z=8)
s3d.join(base, flange)

gusset = s3d.extrude("gusset", s3d.poly([(0, 0), (GUSSET_RUN, 0), (GUSSET_RUN, FLANGE_HEIGHT)]), GUSSET_THICKNESS)
gusset = s3d.at(gusset, x=-1.5, y=-21, z=0, rx=90)
s3d.join(base, gusset)

s3d.hole(base, HOLE_CLEARANCE, depth=BLIND_HOLE_DEPTH, on=s3d.grid(HOLE_COUNT_X, HOLE_COUNT_Y, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=22, z=38))