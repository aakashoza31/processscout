import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
NUM_HOLES_X = 4
NUM_HOLES_Y = 3
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 2.0

base = s3d.box("Parametric block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH), z=BLOCK_HEIGHT-POCKET_DEPTH)
s3d.cut(base, pocket)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(4, 3, 15, 12))
rib_length = POCKET_LENGTH + 2 * RIB_OFFSET
rib_center_x = POCKET_WIDTH / 2 + RIB_OFFSET + RIB_THICKNESS / 2
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), x=rib_center_x)
rib_mirror = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(base, rib, rib_mirror)