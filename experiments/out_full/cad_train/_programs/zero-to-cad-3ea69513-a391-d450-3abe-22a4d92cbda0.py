import sand3d as s3d

CLAMP_LENGTH = 80
CLAMP_WIDTH = 30
CLAMP_THICKNESS = 10
WALL_THICKNESS = 4
EDGE_CHAMFER = 1
SLOT_WIDTH = 8
SLOT_LENGTH = CLAMP_LENGTH / 2
HOLE_DIAMETER = 5
HOLE_DEPTH = 8
HOLE_COUNT = 5
HOLE_EDGE_OFFSET = 10
MOUNT_HOLE_DIA = 6
MOUNT_SPACING = 60
MOUNT_OFFSET_Y = 5

clamp = s3d.extrude("Clamp", s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH, chamfer=EDGE_CHAMFER), CLAMP_THICKNESS)
slot_cut_depth = CLAMP_THICKNESS - 2 * WALL_THICKNESS
slot_tool = s3d.box("Top slot", SLOT_LENGTH, SLOT_WIDTH, slot_cut_depth + WALL_THICKNESS)
slot_tool = s3d.at(slot_tool, z=CLAMP_THICKNESS - slot_cut_depth)
s3d.cut(clamp, slot_tool)
mount_y = CLAMP_WIDTH / 2 - MOUNT_OFFSET_Y
s3d.hole(clamp, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING).move(y=mount_y))
side = s3d.Frame((0, CLAMP_WIDTH / 2, CLAMP_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(clamp, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[side.move(x=-30), side.move(x=-15)])