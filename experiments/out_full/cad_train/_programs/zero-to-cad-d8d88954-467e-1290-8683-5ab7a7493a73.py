import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
WALL_THICKNESS = 5.0
SLOT_LENGTH = 30.0
SLOT_START_WIDTH = 8.0
SLOT_END_WIDTH = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 3.0

base = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
rib = s3d.at(s3d.box("Internal rib", RIB_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), x=-BLOCK_LENGTH / 2 + WALL_THICKNESS + RIB_THICKNESS / 2)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DIST)
slot_profile = s3d.poly([(-SLOT_START_WIDTH / 2, -BLOCK_HEIGHT / 2 + WALL_THICKNESS), (SLOT_START_WIDTH / 2, -BLOCK_HEIGHT / 2 + WALL_THICKNESS), (SLOT_END_WIDTH / 2, BLOCK_HEIGHT / 2 - WALL_THICKNESS), (-SLOT_END_WIDTH / 2, BLOCK_HEIGHT / 2 - WALL_THICKNESS)])
slot_frame = s3d.Frame((0, 0, BLOCK_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
slot = s3d.extrude("Trapezoidal slot cutter", slot_profile, SLOT_LENGTH, both=True, on=slot_frame)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))