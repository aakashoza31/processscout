import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 6.0
FLANGE_HEIGHT = 30.0
FLANGE_THICKNESS = 8.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = FLANGE_THICKNESS - 2.0
POCKET_CHAMFER = 1.5
HOLE_DIAMETER = 8.0
HOLE_CLEARANCE = 2.0
HOLE_SPACING = 40.0
CBORE_DIAMETER = 12.0
CBORE_DEPTH = 2.0
GUSSET_THICKNESS = 4.0
base = s3d.at(s3d.box("base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS), x=2, y=-15, z=12)
flange = s3d.at(s3d.box("flange", BASE_WIDTH, FLANGE_HEIGHT, FLANGE_THICKNESS), x=2, y=30, z=11)
s3d.join(base, flange)
s3d.hole(base, HOLE_DIAMETER + HOLE_CLEARANCE, depth=FLANGE_THICKNESS, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=s3d.grid(2, 1, HOLE_SPACING).move(x=2, y=30, z=19))
pocket = s3d.at(s3d.cylinder("pocket tool", POCKET_DIAMETER, POCKET_DEPTH + 2), x=2, y=42, z=15, rx=90)
s3d.cut(base, pocket)
gusset = s3d.at(s3d.box("gusset", GUSSET_THICKNESS, GUSSET_THICKNESS, FLANGE_HEIGHT), x=-40, y=30, z=0)
s3d.join(base, gusset)