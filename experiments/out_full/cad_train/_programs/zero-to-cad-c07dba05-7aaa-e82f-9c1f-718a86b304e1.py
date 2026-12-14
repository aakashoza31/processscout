import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 6.0
THROUGH_HOLE_DIAMETER = 10.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 20.0
MOUNT_HOLE_OFFSET = 15.0
BLOCK_LENGTH = 30.0
BLOCK_WIDTH = 30.0
BLOCK_HEIGHT = 12.0
RIB_THICKNESS = 2.0
RIB_SPACING = 5.0
RIB_DEPTH = 4.0
CHAMFER_SIZE = 1.0

base = s3d.box("base", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
s3d.hole(base, THROUGH_HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-BRACKET_WIDTH / 2 + MOUNT_HOLE_OFFSET, 0), (-BRACKET_WIDTH / 2 + MOUNT_HOLE_OFFSET + MOUNT_HOLE_SPACING, 0)])
slot = s3d.at(s3d.box("slot_tool", SLOT_WIDTH, SLOT_DEPTH, BRACKET_THICKNESS + 0.01), x=BRACKET_WIDTH / 2 - SLOT_WIDTH / 2, y=BRACKET_HEIGHT / 2 - SLOT_DEPTH / 2)
s3d.cut(base, slot)
block_x = BRACKET_WIDTH / 2 - BLOCK_LENGTH / 2
block_y = BRACKET_HEIGHT / 2 - BLOCK_WIDTH / 2
block = s3d.at(s3d.box("block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), x=block_x, y=block_y)
rib_count = int(BLOCK_LENGTH // (RIB_THICKNESS + RIB_SPACING))
rib_pitch = RIB_THICKNESS + RIB_SPACING
rib_tool = s3d.box("rib_tool", RIB_THICKNESS, BLOCK_WIDTH - 2 * RIB_DEPTH, RIB_DEPTH + 0.01)
rib_frames = s3d.grid(rib_count, 1, rib_pitch).move(x=block_x + (rib_count - 1) * rib_pitch / 2 + rib_pitch / 2, y=block_y, z=BLOCK_HEIGHT - RIB_DEPTH - 0.01)
rib_tools = s3d.at(rib_tool, on=rib_frames)
s3d.cut(block, rib_tools)
s3d.join(base, block)