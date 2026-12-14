import sand3d as s3d

BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 6.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = -10.0
BEARING_DIAMETER = 20.0
BEARING_DEPTH = 10.0
BEARING_OFFSET_Y = 0.0
CHAMFER_DIST = 1.0

base = s3d.box("base_block", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_HEIGHT)
s3d.hole(base, BEARING_DIAMETER, depth=BEARING_DEPTH, on=s3d.Frame((0, BEARING_OFFSET_Y, BLOCK_HEIGHT)))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))
rib_profile = s3d.poly([(0, -BLOCK_WIDTH / 2), (RIB_THICKNESS, -BLOCK_WIDTH / 2), (0, BLOCK_WIDTH / 2)])
rib = s3d.extrude("rib", rib_profile, RIB_HEIGHT)
rib = s3d.at(rib, z=BLOCK_HEIGHT)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DIST, edges="top")