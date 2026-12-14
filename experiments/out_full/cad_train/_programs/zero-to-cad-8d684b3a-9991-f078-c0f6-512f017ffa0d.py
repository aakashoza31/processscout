import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
RECESS_DIAMETER = 30.0
RECESS_DEPTH = 10.0
HOLE_DIAMETER = 4.2
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 12.0
RIB_LENGTH = BLOCK_LENGTH / 2.0

base = s3d.box("Parametric ribbed block", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_HEIGHT)
groove = s3d.at(s3d.box("groove cutter", BLOCK_WIDTH - 2 * GROOVE_WIDTH, BLOCK_LENGTH - 2 * GROOVE_WIDTH, GROOVE_DEPTH + CHAMFER_SIZE), z=BLOCK_HEIGHT - GROOVE_DEPTH)
s3d.cut(base, groove)
s3d.hole(base, RECESS_DIAMETER, depth=RECESS_DEPTH, on=s3d.Frame((0, 0, BLOCK_HEIGHT)).offset(-CHAMFER_SIZE))
s3d.hole(base, HOLE_DIAMETER)
base = s3d.chamfer(base, CHAMFER_SIZE, angle=20)
rib_x = s3d.box("rib x", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
rib_x = s3d.at(rib_x, x=BLOCK_WIDTH / 2 + RIB_LENGTH / 2, z=(BLOCK_HEIGHT - RIB_HEIGHT) / 2)
rib_xn = s3d.transform(s3d.copy(rib_x), mirror="x")
rib_y = s3d.box("rib y", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT)
rib_y = s3d.at(rib_y, y=BLOCK_LENGTH / 2 + RIB_LENGTH / 2, z=(BLOCK_HEIGHT - RIB_HEIGHT) / 2)
rib_yn = s3d.transform(s3d.copy(rib_y), mirror="y")
s3d.join(base, rib_x, rib_xn, rib_y, rib_yn)